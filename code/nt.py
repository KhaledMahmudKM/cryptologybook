"""nt.py — number theory for the book: gcd, inverses, fast powers, CRT, primes.

Pure Python, readable, for learning. Python's own pow(a, e, m) and
pow(a, -1, m) do the same jobs faster; we write them out to see how.
"""

import secrets


def gcd(a, b):
    """Euclid: gcd(a, b) = gcd(b, a mod b)."""
    while b:
        a, b = b, a % b
    return abs(a)


def egcd(a, b):
    """Extended Euclid: returns (g, x, y) with a*x + b*y = g = gcd(a, b)."""
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        q, a, b = a // b, b, a % b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return a, x0, y0


def inverse(a, m):
    """a^-1 mod m, or ValueError if gcd(a, m) != 1."""
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError(f"{a} has no inverse mod {m} (gcd = {g})")
    return x % m


def modpow(base, exp, mod):
    """Square-and-multiply, scanning the exponent's bits from the top."""
    result = 1
    for bit in bin(exp)[2:]:
        result = result * result % mod
        if bit == "1":
            result = result * base % mod
    return result


def crt(residues, moduli):
    """Chinese remainder theorem for pairwise coprime moduli."""
    M = 1
    for m in moduli:
        M *= m
    x = 0
    for r, m in zip(residues, moduli):
        Mi = M // m
        x += r * Mi * inverse(Mi, m)
    return x % M


def is_probable_prime(n, rounds=40):
    """Miller–Rabin. False means composite for sure; True means prime with
    error probability below 4**-rounds."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(rounds):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(bits):
    """A random prime with exactly `bits` bits."""
    while True:
        n = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if is_probable_prime(n):
            return n


def element_order(g, p):
    """Multiplicative order of g mod p (small p only)."""
    k, x = 1, g % p
    while x != 1:
        x = x * g % p
        k += 1
    return k


if __name__ == "__main__":
    print(gcd(1071, 462), egcd(240, 46), inverse(17, 3120), modpow(7, 13, 11))
    print(crt([2, 3, 2], [3, 5, 7]), is_probable_prime(2**127 - 1), random_prime(64))
