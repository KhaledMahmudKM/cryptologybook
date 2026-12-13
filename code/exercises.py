"""exercises.py — checks and reference solutions for the chapter's exercises.

    python3 exercises.py
"""

import math

from ec import INF, Curve, G, N, TOY, ecdsa_sign, fmt


def ex1_count_points():
    """Exercise 1: count the points of y^2 = x^3 + x + 1 over F_23."""
    E = Curve(1, 1, 23)
    pts = E.points()
    print(f"Ex 1: {E} has {len(pts)} + O = {len(pts) + 1} points")
    return len(pts) + 1


def ex2_associativity():
    """Exercise 2: test (P+Q)+R == P+(Q+R) for every triple on the toy curve."""
    pts = TOY.points() + [INF]
    bad = 0
    for P in pts:
        for Q in pts:
            for R in pts:
                if TOY.add(TOY.add(P, Q), R) != TOY.add(P, TOY.add(Q, R)):
                    bad += 1
    print(f"Ex 2: {len(pts) ** 3} triples checked, {bad} failures")
    return bad


def ex3_non_generator():
    """Exercise 3: on y^2 = x^3 + x + 1 over F_23 (28 points), find point orders."""
    E = Curve(1, 1, 23)
    orders = {}
    for P in E.points():
        orders.setdefault(E.order(P), []).append(P)
    print("Ex 3: orders found:", {k: len(v) for k, v in sorted(orders.items())})
    print("      e.g. a point of order 2:", fmt(orders[2][0]) if 2 in orders else "none")
    return orders


def ex4_bsgs(curve, P, Q, n):
    """Exercise 4: baby-step giant-step. Return k with kP = Q, in about sqrt(n) steps."""
    m = math.isqrt(n) + 1
    baby, R = {}, INF
    for j in range(m):  # baby steps: jP
        baby.setdefault(R, j)
        R = curve.add(R, P)
    step = curve.neg(curve.mul(m, P))  # -mP
    R = Q
    for i in range(m):  # giant steps: Q - i*mP
        if R in baby:
            return (i * m + baby[R]) % n
        R = curve.add(R, step)
    return None


def ex5_nonce_reuse():
    """Exercise 5: two signatures with the same nonce k leak the private key."""
    d_secret, k = 7, 3
    z1, z2 = 10, 4
    r1, s1 = ecdsa_sign(TOY, G, N, d_secret, z1, k=k)
    r2, s2 = ecdsa_sign(TOY, G, N, d_secret, z2, k=k)
    assert r1 == r2, "same k gives the same r"
    k_rec = (z1 - z2) * pow(s1 - s2, -1, N) % N
    d_rec = (s1 * k_rec - z1) * pow(r1, -1, N) % N
    print(f"Ex 5: sigs ({r1},{s1}) and ({r2},{s2}) -> k = {k_rec}, d = {d_rec}")
    return d_rec


def ex6_montgomery_ladder(curve, k, P, bits):
    """Exercise 6: Montgomery ladder. Same sequence of operations for every k."""
    R0, R1 = INF, P
    for i in reversed(range(bits)):
        if (k >> i) & 1:
            R0, R1 = curve.add(R0, R1), curve.add(R1, R1)
        else:
            R0, R1 = curve.add(R0, R0), curve.add(R0, R1)
    return R0


if __name__ == "__main__":
    assert ex1_count_points() == 28
    assert ex2_associativity() == 0
    ex3_non_generator()
    k = ex4_bsgs(TOY, G, (16, 4), N)
    print("Ex 4: BSGS finds k =", k)
    assert k == 13
    assert ex5_nonce_reuse() == 7
    assert all(ex6_montgomery_ladder(TOY, k, G, 5) == TOY.mul(k, G) for k in range(N))
    print("Ex 6: Montgomery ladder matches double-and-add for k = 0..18")
    print("All checks pass.")
