"""shamir.py — Shamir secret sharing and additive sharing, to be read.

Shamir (1979): hide the secret as f(0) of a random polynomial of degree t - 1
over a prime field; hand out points f(1), f(2), ... Any t points rebuild f
by Lagrange interpolation; t - 1 points say nothing at all about f(0).
"""

import secrets

PRIME = 2**127 - 1          # a Mersenne prime: shares and secrets live mod this


def split(secret, t, n, p=PRIME):
    """n shares, any t of which recover `secret`."""
    coeffs = [secret % p] + [secrets.randbelow(p) for _ in range(t - 1)]
    def f(x):
        y = 0
        for c in reversed(coeffs):          # Horner's rule
            y = (y * x + c) % p
        return y
    return [(x, f(x)) for x in range(1, n + 1)]


def combine(shares, p=PRIME):
    """Lagrange interpolation at x = 0."""
    secret = 0
    for i, (xi, yi) in enumerate(shares):
        num = den = 1
        for j, (xj, _) in enumerate(shares):
            if i != j:
                num = num * (-xj) % p
                den = den * (xi - xj) % p
        secret = (secret + yi * num * pow(den, -1, p)) % p
    return secret


def additive_shares(value, n, p=PRIME):
    """n random numbers that add up to `value` mod p: any n - 1 of them look random."""
    parts = [secrets.randbelow(p) for _ in range(n - 1)]
    return parts + [(value - sum(parts)) % p]


if __name__ == "__main__":
    s = 123456789
    sh = split(s, 3, 5)
    assert combine(sh[:3]) == combine(sh[2:]) == combine([sh[0], sh[2], sh[4]]) == s
    assert combine(sh[:2]) != s
    print("any 3 of 5 shares recover the secret")
