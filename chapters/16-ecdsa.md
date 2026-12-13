# Signatures: ECDSA

A signature proves that the holder of private key $d$ approved a message, and anyone with the public key $Q = dG$ can check it. ECDSA does this with one fresh random number per signature, the nonce $k$.

## Sign and verify

**Sign** a message whose hash is $z$:

1. Pick a random nonce $k$ in $1 \dots n - 1$.
2. Compute $R = kG$ and set $r = x(R) \bmod n$.
3. Compute $s = k^{-1}(z + r d) \bmod n$. The signature is $(r, s)$.

**Verify** $(r, s)$ against $z$ and $Q$:

1. Compute $w = s^{-1}$, $u_1 = z w$ and $u_2 = r w$, all mod $n$.
2. Compute $X = u_1 G + u_2 Q$.
3. Accept if $x(X) \bmod n = r$.

It works because $u_1 G + u_2 Q = s^{-1}(z + r d)G = kG = R$.

> **Two moduli.** Point coordinates live mod $p$, the field prime (17 here). Signature arithmetic lives mod $n$, the group order (19 here). Mixing them up is the most common bug when implementing ECDSA.

## Worked example

Private key $d = 7$, so $Q = 7G = (0, 6)$. Hash $z = 10$ (a stand-in for a real hash). Nonce $k = 3$. Everything is mod 19.

| Step | Computation | Result |
|---|---|---|
| $R = kG$ | $3G$ | $(10, 6)$, so $r = 10$ |
| $k^{-1}$ | $3 \cdot 13 = 39 \equiv 1$ | $13$ |
| $z + r d$ | $10 + 70 = 80$ | $4$ |
| $s$ | $13 \cdot 4 = 52$ | $14$ |
| **Signature** | | $(10, 14)$ |
| $w = s^{-1}$ | $14 \cdot 15 = 210 \equiv 1$ | $15$ |
| $u_1$, $u_2$ | $10 \cdot 15 = 150$ | $17$, $17$ |
| $X$ | $17G + 17 \cdot 7G = 136G = 3G$ | $(10, 6)$ |
| Check | $x(X) = 10 = r$ | valid |

> **Never reuse k.** Two signatures with the same $k$ share $r$, and anyone can solve for the key: $k = (z_1 - z_2)/(s_1 - s_2)$, then $d = (s_1 k - z_1)/r$, all mod $n$. This exact mistake exposed the PlayStation 3 signing key in 2010. RFC 6979 avoids it by deriving $k$ from the key and message.

## In Python

```python
from ec import TOY, G, N, ecdsa_sign, ecdsa_verify
Q = TOY.mul(7, G)
sig = ecdsa_sign(TOY, G, N, d=7, z=10, k=3)
print(sig)                                   # (10, 14)
print(ecdsa_verify(TOY, G, N, Q, 10, sig))   # True
print(ecdsa_verify(TOY, G, N, Q, 11, sig))   # False
```

## Try it

Sign a hash, then change "verify z" to see the signature fail. Sign two different hashes with the same nonce and compare the $r$ values.

<div id="ec5"></div>
