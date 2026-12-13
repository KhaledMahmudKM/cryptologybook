"""zk.py — Schnorr's zero-knowledge proof of a discrete log, and signatures from it.

Works in the order-q subgroup of Z_p^* for a safe prime p = 2q + 1.
Small built-in parameters (256 bits) keep it fast; they are far too small for real use:
use 2048+ bits or an elliptic curve.
"""

import hashlib
import secrets

# p = 2q + 1, both prime; g = 4 generates the subgroup of order q
P = 0xB7B6597F75EA0E71F1E34B64300E190C958799234AD74F90DA49410CA778354F
Q = (P - 1) // 2
G = 4


def _find_params(bits=64):
    """How such parameters are found (run it to make your own)."""
    from nt import random_prime, is_probable_prime
    while True:
        q = random_prime(bits - 1)
        if is_probable_prime(2 * q + 1):
            return 2 * q + 1, q, 4


def keygen():
    x = secrets.randbelow(Q - 1) + 1          # secret
    return x, pow(G, x, P)                     # (x, y = g^x)


# ---- the interactive protocol: commit, challenge, response ----
def prover_commit():
    r = secrets.randbelow(Q)
    return r, pow(G, r, P)                     # keep r, send t = g^r


def verifier_challenge():
    return secrets.randbelow(Q)


def prover_respond(r, c, x):
    return (r + c * x) % Q                     # s = r + c x


def verifier_check(y, t, c, s):
    return pow(G, s, P) == t * pow(y, c, P) % P   # g^s == t * y^c


def simulate(y):
    """A transcript (t, c, s) that verifies, made WITHOUT the secret:
    pick c and s first, then solve for t. This is why the proof leaks nothing."""
    c, s = secrets.randbelow(Q), secrets.randbelow(Q)
    t = pow(G, s, P) * pow(y, -c, P) % P
    return t, c, s


# ---- Fiat–Shamir: replace the verifier's challenge with a hash -> a signature ----
def _hash(*parts):
    h = hashlib.sha256(b"|".join(str(p).encode() for p in parts)).digest()
    return int.from_bytes(h, "big") % Q


def sign(x, msg: bytes):
    r, t = prover_commit()
    c = _hash(t, msg)
    return c, prover_respond(r, c, x)


def verify(y, msg: bytes, sig):
    c, s = sig
    t = pow(G, s, P) * pow(y, -c, P) % P
    return _hash(t, msg) == c


def _check_params():
    from nt import is_probable_prime
    return is_probable_prime(P) and is_probable_prime(Q) and pow(G, Q, P) == 1


if __name__ == "__main__":
    print("parameters ok:", _check_params())
