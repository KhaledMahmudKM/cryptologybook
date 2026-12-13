"""lwe.py — learning with errors: Regev's public-key encryption, at toy size.

The idea under ML-KEM (Kyber): a random linear system mod q is easy to solve,
but add a little noise to every equation and it becomes hard, even for
quantum computers as far as anyone knows. Parameters here are tiny and
insecure; they are chosen so you can print and read everything.
"""

import secrets

Q = 3329          # the modulus ML-KEM uses
N = 16            # secret length (ML-KEM-768 uses 768, in polynomial form)
M = 40            # number of noisy equations in the public key


def small():
    """Noise from {-2, ..., 2} (a centered binomial, as in ML-KEM)."""
    return sum(secrets.randbelow(2) - secrets.randbelow(2) for _ in range(2))


def keygen(n=N, m=M, q=Q):
    s = [small() for _ in range(n)]                         # secret: small too
    A = [[secrets.randbelow(q) for _ in range(n)] for _ in range(m)]
    e = [small() for _ in range(m)]
    b = [(sum(a * x for a, x in zip(row, s)) + err) % q for row, err in zip(A, e)]
    return s, (A, b)                                        # b = A s + e


def encrypt(pub, bit, q=Q):
    """Add up a random subset of the equations, and hide the bit at q/2."""
    A, b = pub
    pick = [secrets.randbelow(2) for _ in range(len(A))]
    u = [sum(A[i][j] for i in range(len(A)) if pick[i]) % q for j in range(len(A[0]))]
    v = (sum(b[i] for i in range(len(A)) if pick[i]) + bit * (q // 2)) % q
    return u, v


def decrypt(s, ct, q=Q):
    """v - <u, s> = (sum of picked noise) + bit * q/2. Small noise rounds away."""
    u, v = ct
    d = (v - sum(a * x for a, x in zip(u, s))) % q
    return 1 if q // 4 < d < 3 * q // 4 else 0


def noise_of(s, ct, bit, q=Q):
    """How far the decryption value landed from its target (0 or q/2)."""
    u, v = ct
    d = (v - sum(a * x for a, x in zip(u, s)) - bit * (q // 2)) % q
    return d if d <= q // 2 else d - q


if __name__ == "__main__":
    s, pub = keygen()
    bits = [secrets.randbelow(2) for _ in range(200)]
    assert [decrypt(s, encrypt(pub, b)) for b in bits] == bits
    print("200 random bits decrypted correctly")
