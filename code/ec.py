"""ec.py — a small, readable elliptic-curve toolkit for learning.

Short Weierstrass curves  y^2 = x^3 + a*x + b  over the prime field F_p.
Pure Python, no dependencies. NOT for production use: it is not
constant-time and does no input validation beyond the basics.

Run this file to see the chapter's worked examples:
    python3 ec.py
"""

from __future__ import annotations

import hashlib
import secrets
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Points and curves
# ---------------------------------------------------------------------------

INF = None  # the point at infinity, O: the group's identity


@dataclass(frozen=True)
class Curve:
    a: int
    b: int
    p: int

    def __post_init__(self):
        # Non-singular check: the discriminant 4a^3 + 27b^2 must be non-zero mod p
        if (4 * self.a**3 + 27 * self.b**2) % self.p == 0:
            raise ValueError("singular curve: 4a^3 + 27b^2 = 0 mod p")

    def __str__(self):
        return f"y^2 = x^3 + {self.a}x + {self.b} over F_{self.p}"

    # -- membership --------------------------------------------------------
    def contains(self, P) -> bool:
        if P is INF:
            return True
        x, y = P
        return (y * y - (x**3 + self.a * x + self.b)) % self.p == 0

    # -- group law ---------------------------------------------------------
    def neg(self, P):
        if P is INF:
            return INF
        x, y = P
        return (x, (-y) % self.p)

    def add(self, P, Q):
        """Add two points with the chord-and-tangent rule."""
        if P is INF:
            return Q
        if Q is INF:
            return P
        x1, y1 = P
        x2, y2 = Q
        p = self.p
        if x1 == x2 and (y1 + y2) % p == 0:
            return INF  # P + (-P) = O  (vertical line)
        if P == Q:
            lam = (3 * x1 * x1 + self.a) * pow(2 * y1, -1, p) % p  # tangent slope
        else:
            lam = (y2 - y1) * pow(x2 - x1, -1, p) % p  # chord slope
        x3 = (lam * lam - x1 - x2) % p
        y3 = (lam * (x1 - x3) - y1) % p
        return (x3, y3)

    def mul(self, k: int, P):
        """Scalar multiplication k*P by double-and-add (left to right)."""
        if k < 0:
            return self.mul(-k, self.neg(P))
        R = INF
        for bit in bin(k)[2:]:
            R = self.add(R, R)  # double
            if bit == "1":
                R = self.add(R, P)  # add
        return R

    # -- enumeration (toy curves only) ------------------------------------
    def points(self):
        """All affine points, by brute force. Only for small p."""
        squares = {}
        for y in range(self.p):
            squares.setdefault(y * y % self.p, []).append(y)
        pts = []
        for x in range(self.p):
            rhs = (x**3 + self.a * x + self.b) % self.p
            for y in squares.get(rhs, []):
                pts.append((x, y))
        return pts

    def order(self, P) -> int:
        """Order of P by walking P, 2P, 3P, ... (toy curves only)."""
        k, R = 1, P
        while R is not INF:
            R = self.add(R, P)
            k += 1
        return k


def fmt(P) -> str:
    return "O" if P is INF else f"({P[0]}, {P[1]})"


# ---------------------------------------------------------------------------
# Real-number geometry (for the pictures)
# ---------------------------------------------------------------------------

def add_real(a: float, P, Q):
    """Chord-and-tangent over the real numbers (floats)."""
    (x1, y1), (x2, y2) = P, Q
    if P == Q:
        lam = (3 * x1 * x1 + a) / (2 * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    y3 = lam * (x1 - x3) - y1
    return (x3, y3), lam


# ---------------------------------------------------------------------------
# Protocols: ECDH and ECDSA
# ---------------------------------------------------------------------------

def keygen(curve: Curve, G, n: int, d: int | None = None):
    d = d if d is not None else secrets.randbelow(n - 1) + 1
    return d, curve.mul(d, G)


def ecdh_shared(curve: Curve, my_secret: int, their_public):
    return curve.mul(my_secret, their_public)


def hash_to_int(msg: bytes, n: int) -> int:
    """SHA-256 the message and reduce it mod n (toy simplification:
    real ECDSA keeps the leftmost bitlen(n) bits instead)."""
    return int.from_bytes(hashlib.sha256(msg).digest(), "big") % n


def ecdsa_sign(curve, G, n, d, z, k=None):
    """Sign hash value z with private key d. k is the per-signature nonce."""
    while True:
        kk = k if k is not None else secrets.randbelow(n - 1) + 1
        R = curve.mul(kk, G)
        r = R[0] % n
        if r == 0:
            k = None
            continue
        s = pow(kk, -1, n) * (z + r * d) % n
        if s == 0:
            k = None
            continue
        return r, s


def ecdsa_verify(curve, G, n, Q, z, sig) -> bool:
    r, s = sig
    if not (1 <= r < n and 1 <= s < n):
        return False
    w = pow(s, -1, n)
    u1, u2 = z * w % n, r * w % n
    X = curve.add(curve.mul(u1, G), curve.mul(u2, Q))
    return X is not INF and X[0] % n == r


# ---------------------------------------------------------------------------
# Standard curve: secp256k1 (Bitcoin, Ethereum)
# ---------------------------------------------------------------------------

SECP256K1 = Curve(
    a=0,
    b=7,
    p=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F,
)
SECP256K1_G = (
    0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
    0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8,
)
SECP256K1_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


# ---------------------------------------------------------------------------
# The chapter's worked examples
# ---------------------------------------------------------------------------

TOY = Curve(a=2, b=2, p=17)
G = (5, 1)
N = 19  # order of G (and of the whole group: 19 is prime)


def demo():
    print("=" * 60)
    print("Toy curve:", TOY)
    pts = TOY.points()
    print(f"{len(pts)} affine points + O = {len(pts) + 1} points")
    print(" ", " ".join(fmt(P) for P in pts))

    print("\nWorked example: P + Q with P=(5,1), Q=(6,3)")
    P, Q = (5, 1), (6, 3)
    lam = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, TOY.p) % TOY.p
    print(f"  slope = (3-1)/(6-5) = {lam} mod 17")
    print("  P + Q =", fmt(TOY.add(P, Q)))

    print("\nWorked example: 2G with G=(5,1)")
    lam = (3 * 5 * 5 + 2) * pow(2 * 1, -1, 17) % 17
    print(f"  slope = (3*25+2)/(2*1) = 77 * 2^-1 = 77 * 9 = {lam} mod 17")
    print("  2G =", fmt(TOY.mul(2, G)))

    print("\nThe cyclic group generated by G:")
    R = INF
    for k in range(1, N + 1):
        R = TOY.add(R, G)
        print(f"  {k:2d}G = {fmt(R)}")
    print("  order of G =", TOY.order(G))

    print("\nDouble-and-add for 13G (13 = 0b1101):")
    R = INF
    for bit in bin(13)[2:]:
        R = TOY.add(R, R)
        step = f"  bit {bit}: double -> {fmt(R)}"
        if bit == "1":
            R = TOY.add(R, G)
            step += f", add G -> {fmt(R)}"
        print(step)

    print("\nDiscrete log by brute force: find k with kG = (16, 4)")
    target, R = (16, 4), INF
    for k in range(1, N + 1):
        R = TOY.add(R, G)
        if R == target:
            print("  k =", k)
            break

    print("\nECDH on the toy curve")
    a, A = keygen(TOY, G, N, d=3)
    b, B = keygen(TOY, G, N, d=7)
    print(f"  Alice: a={a}, A=aG={fmt(A)}")
    print(f"  Bob:   b={b}, B=bG={fmt(B)}")
    print(f"  Alice computes aB = {fmt(ecdh_shared(TOY, a, B))}")
    print(f"  Bob   computes bA = {fmt(ecdh_shared(TOY, b, A))}")

    print("\nECDSA on the toy curve (z = 10 stands in for the hash)")
    d, Qpub = keygen(TOY, G, N, d=7)
    z, k = 10, 3
    sig = ecdsa_sign(TOY, G, N, d, z, k=k)
    print(f"  private d={d}, public Q={fmt(Qpub)}, nonce k={k}")
    print(f"  signature (r, s) = {sig}")
    print("  verify:", ecdsa_verify(TOY, G, N, Qpub, z, sig))
    print("  verify with z=11:", ecdsa_verify(TOY, G, N, Qpub, 11, sig))

    print("\nsecp256k1: ECDH with real-size keys")
    a, A = keygen(SECP256K1, SECP256K1_G, SECP256K1_N)
    b, B = keygen(SECP256K1, SECP256K1_G, SECP256K1_N)
    s1 = ecdh_shared(SECP256K1, a, B)
    s2 = ecdh_shared(SECP256K1, b, A)
    print("  shared x =", hex(s1[0]))
    print("  match:", s1 == s2)
    z = hash_to_int(b"hello, curves", SECP256K1_N)
    sig = ecdsa_sign(SECP256K1, SECP256K1_G, SECP256K1_N, a, z)
    print("  ECDSA verify:", ecdsa_verify(SECP256K1, SECP256K1_G, SECP256K1_N, A, z, sig))


if __name__ == "__main__":
    demo()
