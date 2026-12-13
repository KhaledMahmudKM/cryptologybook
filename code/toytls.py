"""toytls.py — a TLS 1.3-shaped handshake built from this book's pieces.

Same message flow and key schedule shape as RFC 8446, with simplifications:
ECDH on secp256k1 (real TLS: X25519 or P-256), ECDSA from ec.py, toy
certificates from pki.py, ChaCha20-Poly1305 from chacha.py, and JSON
messages instead of TLS's binary encoding. For learning only.
"""

import hashlib
import json
import secrets

from chacha import aead_encrypt, aead_decrypt
from ec import SECP256K1 as C, SECP256K1_G as G, SECP256K1_N as N, keygen, ecdh_shared, ecdsa_sign, ecdsa_verify
from kdf import hkdf_extract, hkdf_expand, hmac_sha256
from pki import validate_chain, public_key_of


def H(data):
    return hashlib.sha256(data).digest()


def enc(msg):
    return json.dumps(msg, sort_keys=True).encode()


def expand_label(secret, label, context, length=32):
    """HKDF-Expand-Label from RFC 8446, section 7.1."""
    full = b"tls13 " + label.encode()
    info = length.to_bytes(2, "big") + bytes([len(full)]) + full + bytes([len(context)]) + context
    return hkdf_expand(secret, info, length)


def derive_secret(secret, label, transcript):
    return expand_label(secret, label, H(transcript))


def key_schedule(shared_x, transcript_hello):
    """Early secret -> handshake secret -> master secret, as in RFC 8446 section 7.1."""
    early = hkdf_extract(bytes(32), bytes(32))                      # no pre-shared key
    hs = hkdf_extract(derive_secret(early, "derived", b""), shared_x)
    c_hs = derive_secret(hs, "c hs traffic", transcript_hello)
    s_hs = derive_secret(hs, "s hs traffic", transcript_hello)
    master = hkdf_extract(derive_secret(hs, "derived", b""), bytes(32))
    return {"handshake": hs, "c_hs": c_hs, "s_hs": s_hs, "master": master}


def traffic_key(secret):
    return expand_label(secret, "key", b"", 32), expand_label(secret, "iv", b"", 12)


def handshake(pki, hostname, today="2026-12-05", log=print):
    """Run both sides in one function and return (client_app_key, server_app_key)."""
    # 1. ClientHello: random + ECDH key share
    c_priv, c_pub = keygen(C, G, N)
    ch = {"type": "ClientHello", "random": secrets.token_hex(16), "key_share": [hex(c_pub[0]), hex(c_pub[1])],
          "cipher_suites": ["TOY_CHACHA20_POLY1305_SHA256"], "server_name": hostname}
    transcript = enc(ch)
    log("C → S  ClientHello (with key share)")

    # 2. ServerHello: random + its own key share. Both sides can now compute the ECDH secret.
    s_priv, s_pub = keygen(C, G, N)
    sh = {"type": "ServerHello", "random": secrets.token_hex(16), "key_share": [hex(s_pub[0]), hex(s_pub[1])],
          "cipher_suite": "TOY_CHACHA20_POLY1305_SHA256"}
    transcript += enc(sh)
    log("S → C  ServerHello (with key share)")
    shared_s = ecdh_shared(C, s_priv, c_pub)[0].to_bytes(32, "big")
    shared_c = ecdh_shared(C, c_priv, (int(sh["key_share"][0], 16), int(sh["key_share"][1], 16)))[0].to_bytes(32, "big")
    ks_s, ks_c = key_schedule(shared_s, transcript), key_schedule(shared_c, transcript)
    assert ks_s == ks_c
    log("        both: handshake keys derived; everything below is encrypted")

    # 3. Server: Certificate, CertificateVerify (signature over the transcript), Finished
    key, iv = traffic_key(ks_s["s_hs"])
    cert_msg = {"type": "Certificate", "chain": [pki["leaf"], pki["inter"]]}
    transcript += enc(cert_msg)
    z = int.from_bytes(H(b"TLS 1.3, server CertificateVerify\x00" + H(transcript)), "big") % N
    cv = {"type": "CertificateVerify", "signature": list(ecdsa_sign(C, G, N, pki["server_key"], z))}
    transcript += enc(cv)
    s_fin_key = expand_label(ks_s["s_hs"], "finished", b"")
    s_fin = {"type": "Finished", "verify_data": hmac_sha256(s_fin_key, H(transcript)).hex()}
    flight = aead_encrypt(key, iv, enc([cert_msg, cv, s_fin]))
    log(f"S → C  {{Certificate, CertificateVerify, Finished}}  ({len(flight)} encrypted bytes)")

    # 4. Client: decrypt, validate the chain, check the signature and the Finished MAC
    ck, civ = traffic_key(ks_c["s_hs"])
    cert_msg2, cv2, s_fin2 = json.loads(aead_decrypt(ck, civ, flight))
    ok, why = validate_chain(cert_msg2["chain"], [pki["root"]], today, hostname)
    log(f"        client checks certificate chain: {why}")
    if not ok:
        raise ValueError(why)
    t = enc(ch) + enc(sh) + enc(cert_msg2)
    z2 = int.from_bytes(H(b"TLS 1.3, server CertificateVerify\x00" + H(t)), "big") % N
    if not ecdsa_verify(C, G, N, public_key_of(cert_msg2["chain"][0]), z2, tuple(cv2["signature"])):
        raise ValueError("CertificateVerify signature is bad")
    t += enc(cv2)
    if hmac_sha256(expand_label(ks_c["s_hs"], "finished", b""), H(t)).hex() != s_fin2["verify_data"]:
        raise ValueError("server Finished is bad")
    log("        client checks CertificateVerify and Finished: ok")
    t += enc(s_fin2)

    # 5. Client Finished, then application keys from the master secret
    c_fin = hmac_sha256(expand_label(ks_c["c_hs"], "finished", b""), H(t))
    log("C → S  {Finished}")
    c_app = derive_secret(ks_c["master"], "c ap traffic", t)
    s_app = derive_secret(ks_s["master"], "c ap traffic", transcript + enc(s_fin))
    log(f"        application keys match: {c_app == s_app}")
    return traffic_key(c_app)


if __name__ == "__main__":
    from pki import demo_pki
    key, iv = handshake(demo_pki(), "shop.example")
    box = aead_encrypt(key, iv, b"GET / HTTP/1.1")
    print(aead_decrypt(key, iv, box))
