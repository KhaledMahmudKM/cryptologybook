"""attacks.py — classic attacks on discrete logs and factoring, to be read.

Each one works on toy sizes and shows why real parameters must be large
and well chosen. Everything here is exponential (or worse) in the bit
length, except the special cases that bad parameters create.
"""

import math
import random

from nt import gcd, inverse, crt


# ---------------------------------------------------------------------------
# Discrete logarithms: find x with g^x = h (mod p)
# ---------------------------------------------------------------------------

def dlog_brute(g, h, p):
    x, y = 0, 1
    while y != h:
        y = y * g % p
        x += 1
        if x > p:
            return None
    return x


def bsgs(g, h, p, n=None):
    """Baby-step giant-step: about sqrt(n) time and memory. n = order of g."""
    n = n or p - 1
    m = math.isqrt(n) + 1
    table = {}
    e = 1
    for j in range(m):                       # baby steps: g^j
        table.setdefault(e, j)
        e = e * g % p
    factor = pow(g, -m, p)                   # g^-m
    y = h
    for i in range(m):                       # giant steps: h * g^(-im)
        if y in table:
            return i * m + table[y]
        y = y * factor % p
    return None


def pohlig_hellman(g, h, p, factors):
    """When p - 1 = product of small prime powers, solve in each small subgroup
    and glue the answers with CRT. `factors` = {prime: exponent} of p - 1."""
    n = p - 1
    residues, moduli = [], []
    for q, k in factors.items():
        qk = q ** k
        gi, hi = pow(g, n // qk, p), pow(h, n // qk, p)
        residues.append(bsgs(gi, hi, p, qk))
        moduli.append(qk)
    return crt(residues, moduli)


# ---------------------------------------------------------------------------
# Factoring n = p * q
# ---------------------------------------------------------------------------

def trial_division(n):
    if n % 2 == 0:
        return 2
    f = 3
    while f * f <= n:
        if n % f == 0:
            return f
        f += 2
    return n


def pollard_rho(n, seed=2, c=1):
    """Floyd cycle-finding on x -> x^2 + c mod n. About n^(1/4) steps."""
    if n % 2 == 0:
        return 2
    x = y = seed
    d = 1
    while d == 1:
        x = (x * x + c) % n
        y = (y * y + c) % n
        y = (y * y + c) % n
        d = gcd(abs(x - y), n)
    return d if d != n else pollard_rho(n, seed + 1, c + 1)


def fermat(n, max_steps=10**6):
    """Fast when p and q are close: n = a^2 - b^2 = (a - b)(a + b)."""
    a = math.isqrt(n)
    if a * a < n:
        a += 1
    for _ in range(max_steps):
        b2 = a * a - n
        b = math.isqrt(b2)
        if b * b == b2:
            return a - b
        a += 1
    return None


def pollard_p_minus_1(n, bound=10**5):
    """Fast when p - 1 has only small prime factors."""
    a = 2
    for j in range(2, bound):
        a = pow(a, j, n)
        d = gcd(a - 1, n)
        if 1 < d < n:
            return d
    return None


def common_factor(n1, n2):
    """Two RSA moduli that share a prime: gcd finds it instantly."""
    return gcd(n1, n2)


def cube_root(x):
    """Integer cube root (for the small-e attack on unpadded RSA)."""
    lo, hi = 0, 1 << ((x.bit_length() + 2) // 3 + 1)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** 3 < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    p, g = 1019, 2
    h = pow(g, 777, p)
    print(dlog_brute(g, h, p), bsgs(g, h, p))
    print(pollard_rho(10403), fermat(10403), trial_division(10403))
