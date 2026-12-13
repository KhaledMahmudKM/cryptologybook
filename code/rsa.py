"""rsa.py — RSA key generation, encryption, signatures and padding, to be read.

Textbook RSA (no padding) is shown because it is easy to follow, and then
broken in the chapter. Real systems use OAEP for encryption and PSS for
signatures; `oaep_encrypt`/`oaep_decrypt` below follow RFC 8017 with SHA-256.
"""

import hashlib
import secrets

from nt import inverse, random_prime, gcd


def keygen(bits=1024, e=65537):
    """Returns (n, e, d, p, q). n has about `bits` bits."""
    while True:
        p, q = random_prime(bits // 2), random_prime(bits // 2)
        phi = (p - 1) * (q - 1)
        if p != q and gcd(e, phi) == 1:
            return p * q, e, inverse(e, phi), p, q


def encrypt(m, n, e):
    return pow(m, e, n)


def decrypt(c, n, d):
    return pow(c, d, n)


def decrypt_crt(c, p, q, d):
    """About 4x faster: two half-size exponentiations, recombined with CRT."""
    dp, dq, qinv = d % (p - 1), d % (q - 1), inverse(q, p)
    mp, mq = pow(c, dp, p), pow(c, dq, q)
    return mq + q * ((qinv * (mp - mq)) % p)


def sign(message, n, d):
    """Hash-then-sign (simplified: the hash is reduced mod n, no PSS padding)."""
    h = int.from_bytes(hashlib.sha256(message).digest(), "big") % n
    return pow(h, d, n)


def verify(message, sig, n, e):
    h = int.from_bytes(hashlib.sha256(message).digest(), "big") % n
    return pow(sig, e, n) == h


# ---- OAEP (RFC 8017, section 7.1) with SHA-256 and MGF1 ----
def _mgf1(seed, length):
    out, counter = b"", 0
    while len(out) < length:
        out += hashlib.sha256(seed + counter.to_bytes(4, "big")).digest()
        counter += 1
    return out[:length]


def _xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def oaep_encrypt(msg, n, e, label=b""):
    k = (n.bit_length() + 7) // 8
    hlen = 32
    if len(msg) > k - 2 * hlen - 2:
        raise ValueError("message too long")
    lhash = hashlib.sha256(label).digest()
    db = lhash + b"\x00" * (k - len(msg) - 2 * hlen - 2) + b"\x01" + msg
    seed = secrets.token_bytes(hlen)
    masked_db = _xor(db, _mgf1(seed, k - hlen - 1))
    masked_seed = _xor(seed, _mgf1(masked_db, hlen))
    em = b"\x00" + masked_seed + masked_db
    return pow(int.from_bytes(em, "big"), e, n).to_bytes(k, "big")


def oaep_decrypt(ct, n, d, label=b""):
    k = (n.bit_length() + 7) // 8
    hlen = 32
    em = pow(int.from_bytes(ct, "big"), d, n).to_bytes(k, "big")
    masked_seed, masked_db = em[1:1 + hlen], em[1 + hlen:]
    seed = _xor(masked_seed, _mgf1(masked_db, hlen))
    db = _xor(masked_db, _mgf1(seed, k - hlen - 1))
    rest = db[hlen:].lstrip(b"\x00")
    if em[0] != 0 or db[:hlen] != hashlib.sha256(label).digest() or not rest.startswith(b"\x01"):
        raise ValueError("decryption error")
    return rest[1:]


if __name__ == "__main__":
    n, e, d, p, q = keygen(1024)
    m = 42
    assert decrypt(encrypt(m, n, e), n, d) == m == decrypt_crt(encrypt(m, n, e), p, q, d)
    assert verify(b"hi", sign(b"hi", n, d), n, e)
    assert oaep_decrypt(oaep_encrypt(b"secret", n, e), n, d) == b"secret"
    print("RSA round-trips; n has", n.bit_length(), "bits")
