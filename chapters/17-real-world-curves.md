# Real-World Curves

The code that ran on 19 points runs unchanged on curves with about $2^{256}$ points. Only the parameters change.

## The curves you'll meet

| Curve | Equation | Field prime $p$ | Where you meet it |
|---|---|---|---|
| secp256k1 | $y^2 = x^3 + 7$ | $2^{256} - 2^{32} - 977$ | Bitcoin, Ethereum |
| P-256 | $y^2 = x^3 - 3x + b$ | $2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$ | TLS, passkeys, smart cards |
| Curve25519 | $y^2 = x^3 + 486662x^2 + x$ | $2^{255} - 19$ | X25519 key exchange: TLS 1.3, SSH, Signal |
| Ed25519 | $-x^2 + y^2 = 1 + d x^2 y^2$ | $2^{255} - 19$ | EdDSA signatures: SSH, Git, Signal |

Curve25519 (Montgomery form) and Ed25519 (twisted Edwards form) are the same curve in two coordinate systems. Their forms make addition faster and easier to implement safely, but the group behaves exactly like the toy one.

## What the toy code leaves out

- **Constant time.** Double-and-add branches on secret bits; real libraries don't.
- **Point validation.** Every received point must be checked to lie on the curve.
- **Nonces.** ECDSA needs a fresh, unpredictable $k$ per signature, or RFC 6979's deterministic one.
- **Hashing.** Real ECDSA keeps the leftmost bits of the hash rather than reducing it mod $n$.

> **Quantum computers.** Shor's algorithm solves the ECDLP in polynomial time on a large enough quantum computer. NIST plans to deprecate elliptic-curve and RSA algorithms after 2030 in favour of post-quantum schemes (NIST IR 8547, draft). For real systems, use a vetted library such as Python's `cryptography` or libsodium.

## In Python

```python
from ec import SECP256K1 as C, SECP256K1_G as G, SECP256K1_N as N, keygen, ecdh_shared
a, A = keygen(C, G, N)
b, B = keygen(C, G, N)
print(ecdh_shared(C, a, B) == ecdh_shared(C, b, A))   # True
print(hex(C.mul(2, G)[0]))   # 0xc6047f9441ed7d6d3045406e95c07cd85c778e4b8cef3ca7abac09b95c709ee5
```

## Try it

Turn a secp256k1 private key into its public key. Key 1 gives $G$ itself; key 2 gives the value in the listing above. The [appendix](a1-appendix-code-test-vectors-exercises.md) lists more test vectors.

<div id="ec6"></div>
