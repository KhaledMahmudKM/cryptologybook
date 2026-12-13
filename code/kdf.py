"""kdf.py — key derivation: HKDF (RFC 5869) and PBKDF2 (RFC 8018), written out.

Built only on hmac + hashlib.sha256, so it also runs in the browser's Python.
Python's hashlib.pbkdf2_hmac does the same job faster where OpenSSL is present.
"""

import hashlib
import hmac


def hmac_sha256(key, msg):
    return hmac.new(key, msg, hashlib.sha256).digest()


def hkdf_extract(salt, ikm):
    """Concentrate the entropy of input keying material into a 32-byte PRK."""
    return hmac_sha256(salt or bytes(32), ikm)


def hkdf_expand(prk, info, length):
    """Stretch a PRK into `length` bytes, bound to a context label `info`."""
    out, t, i = b"", b"", 1
    while len(out) < length:
        t = hmac_sha256(prk, t + info + bytes([i]))
        out += t
        i += 1
    return out[:length]


def hkdf(ikm, salt=b"", info=b"", length=32):
    return hkdf_expand(hkdf_extract(salt, ikm), info, length)


def pbkdf2_sha256(password, salt, iterations, length=32):
    """PBKDF2-HMAC-SHA256: each output block is an XOR of `iterations` HMACs."""
    out, block = b"", 1
    while len(out) < length:
        u = hmac_sha256(password, salt + block.to_bytes(4, "big"))
        acc = int.from_bytes(u, "big")
        for _ in range(iterations - 1):
            u = hmac_sha256(password, u)
            acc ^= int.from_bytes(u, "big")
        out += acc.to_bytes(32, "big")
        block += 1
    return out[:length]


if __name__ == "__main__":
    # RFC 5869, test case 1
    okm = hkdf(bytes([0x0b] * 22), bytes(range(13)), bytes(range(0xf0, 0xfa)), 42)
    assert okm.hex() == ("3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf"
                         "34007208d5b887185865"), okm.hex()
    assert pbkdf2_sha256(b"password", b"salt", 1000) == hashlib.pbkdf2_hmac("sha256", b"password", b"salt", 1000)
    print("HKDF matches RFC 5869 test case 1; PBKDF2 matches hashlib")
