# Key Exchange: ECDH

Elliptic-curve Diffie–Hellman lets two people who have never met agree on a shared secret over a public channel. Everyone knows the curve and $G$; each side keeps one number to itself.

## The protocol

<!-- fig:ecdh -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 376" role="img" aria-label="ECDH message flow between Alice and Bob"><defs><marker id="ec-dh-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Both sides reach abG; an eavesdropper sees only G, A and B</text><rect x="260" y="60" width="240" height="296" rx="8" style="fill:var(--bg-soft,#f2f4f6)"/><text x="380.0" y="82.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">Public channel</text><text x="380.0" y="320.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">Eve sees G, A and B.</text><text x="380.0" y="338.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">Finding a or b from them is the ECDLP.</text><text x="130.0" y="80.0" font-size="15" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">Alice</text><text x="630.0" y="80.0" font-size="15" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">Bob</text><path d="M130 140.0V168.0" marker-end="url(#ec-dh-arrow)" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><path d="M130 216.0V244.0" marker-end="url(#ec-dh-arrow)" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><path d="M630 140.0V168.0" marker-end="url(#ec-dh-arrow)" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><path d="M630 216.0V244.0" marker-end="url(#ec-dh-arrow)" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><path d="M236.0 192L524.0 268" marker-end="url(#ec-dh-arrow)" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><path d="M524.0 192L236.0 268" marker-end="url(#ec-dh-arrow)" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="272.0" y="188.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">A goes to Bob</text><text x="488.0" y="188.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">B goes to Alice</text><rect x="24.0" y="92.0" width="212" height="48" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="130.0" y="120.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">Pick secret a</text><rect x="24.0" y="168.0" width="212" height="48" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="130.0" y="196.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">Publish A = aG</text><rect x="24.0" y="244.0" width="212" height="48" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="130.0" y="272.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">Compute aB = abG</text><rect x="524.0" y="92.0" width="212" height="48" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="630.0" y="120.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">Pick secret b</text><rect x="524.0" y="168.0" width="212" height="48" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="630.0" y="196.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">Publish B = bG</text><rect x="524.0" y="244.0" width="212" height="48" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="630.0" y="272.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">Compute bA = abG</text></svg><figcaption>Figure 15.1. Elliptic-curve Diffie–Hellman.</figcaption></figure>
<!-- /fig -->

1. Alice picks a secret $a$ and publishes $A = aG$.
2. Bob picks a secret $b$ and publishes $B = bG$.
3. Alice computes $aB = a(bG)$. Bob computes $bA = b(aG)$.
4. Both equal $(ab)G$. An eavesdropper sees $G$, $A$ and $B$, but getting $a$ or $b$ from them is the [discrete log problem](14-scalar-multiplication.md).

## Worked example

On the toy curve, with $G = (5, 1)$ and $n = 19$:

| | Alice | Bob |
|---|---|---|
| Private key | $a = 3$ | $b = 7$ |
| Public key | $A = 3G = (10, 6)$ | $B = 7G = (0, 6)$ |
| Computes | $3B = 21G$ | $7A = 21G$ |
| Reduce mod 19 | $21G = 2G$ | $21G = 2G$ |
| Shared secret | $(6, 3)$ | $(6, 3)$ |

> **Don't use the point as the key.** In practice the shared point's x-coordinate goes through a key-derivation function such as HKDF to produce the symmetric key. Each side must also check that the point it receives is on the curve: skipping that check enables *invalid-curve attacks* that leak the private key.

## In Python

```python
from ec import TOY, G, N, keygen, ecdh_shared, fmt
a, A = keygen(TOY, G, N, d=3)
b, B = keygen(TOY, G, N, d=7)
print(fmt(ecdh_shared(TOY, a, B)), fmt(ecdh_shared(TOY, b, A)))   # (6, 3) (6, 3)
```

## Try it

Pick any two secrets from 1 to 18 and confirm both sides land on the same point, $(ab \bmod 19)G$.

<div id="ec4"></div>
