"""pki.py — a toy public-key infrastructure: certificates, chains, validation.

Real certificates are X.509 structures in DER; here a certificate is a small
dict serialised as canonical JSON and signed with ECDSA over secp256k1 (ec.py).
The checks a browser makes are the same ones `validate_chain` makes.
"""

import hashlib
import json

from ec import SECP256K1 as C, SECP256K1_G as G, SECP256K1_N as N, keygen, ecdsa_sign, ecdsa_verify


def _z(data: bytes) -> int:
    return int.from_bytes(hashlib.sha256(data).digest(), "big") % N


def tbs(cert):
    """The 'to-be-signed' bytes: everything except the signature."""
    body = {k: v for k, v in cert.items() if k != "signature"}
    return json.dumps(body, sort_keys=True, separators=(",", ":")).encode()


def new_keypair():
    return keygen(C, G, N)                       # (private int, public point)


def issue(subject, public_key, issuer, issuer_private, not_before, not_after,
          is_ca=False, names=(), serial=1):
    cert = {
        "serial": serial, "subject": subject, "issuer": issuer,
        "public_key": [hex(public_key[0]), hex(public_key[1])],
        "not_before": not_before, "not_after": not_after,
        "is_ca": is_ca, "names": list(names),
    }
    cert["signature"] = list(ecdsa_sign(C, G, N, issuer_private, _z(tbs(cert))))
    return cert


def public_key_of(cert):
    return (int(cert["public_key"][0], 16), int(cert["public_key"][1], 16))


def validate_chain(chain, roots, today, hostname, revoked=()):
    """chain = [leaf, intermediate, ..., root-signed cert]; roots = trusted self-signed certs.
    Returns (ok, reason)."""
    leaf = chain[0]
    if hostname not in leaf["names"]:
        return False, f"name mismatch: {hostname} not in {leaf['names']}"
    for i, cert in enumerate(chain):
        if not cert["not_before"] <= today <= cert["not_after"]:
            return False, f"{cert['subject']}: expired or not yet valid"
        if cert["serial"] in revoked:
            return False, f"{cert['subject']}: revoked"
        if i > 0 and not cert["is_ca"]:
            return False, f"{cert['subject']}: not allowed to issue certificates"
        issuer_cert = chain[i + 1] if i + 1 < len(chain) else next(
            (r for r in roots if r["subject"] == cert["issuer"]), None)
        if issuer_cert is None:
            return False, f"{cert['issuer']}: not a trusted root"
        if issuer_cert["subject"] != cert["issuer"]:
            return False, f"{cert['subject']}: issuer name does not match"
        if not ecdsa_verify(C, G, N, public_key_of(issuer_cert), _z(tbs(cert)), tuple(cert["signature"])):
            return False, f"{cert['subject']}: bad signature"
    return True, "valid chain"


def demo_pki():
    """A root CA, an intermediate and a server certificate."""
    root_d, root_Q = new_keypair()
    root = issue("Toy Root CA", root_Q, "Toy Root CA", root_d, "2024-01-01", "2044-01-01", True, serial=1)
    int_d, int_Q = new_keypair()
    inter = issue("Toy Issuing CA", int_Q, "Toy Root CA", root_d, "2025-01-01", "2030-01-01", True, serial=2)
    srv_d, srv_Q = new_keypair()
    leaf = issue("shop.example", srv_Q, "Toy Issuing CA", int_d, "2026-09-01", "2026-12-30",
                 names=["shop.example", "www.shop.example"], serial=3)
    return {"root": root, "inter": inter, "leaf": leaf, "server_key": srv_d, "inter_key": int_d}


if __name__ == "__main__":
    p = demo_pki()
    print(validate_chain([p["leaf"], p["inter"]], [p["root"]], "2026-12-05", "shop.example"))
    print(validate_chain([p["leaf"], p["inter"]], [p["root"]], "2026-12-05", "evil.example"))
