# Scalar Multiplication and the Discrete Log

Adding a point to itself $k$ times is fast, even for enormous $k$. Undoing it, finding $k$ from the result, is believed to be infeasible. That one-way street is what elliptic-curve cryptography is built on.

## Walking around the group

With $O$ as zero and chord-and-tangent as $+$, the points form a group. Start at $G = (5, 1)$ and keep adding $G$: every point appears exactly once before the walk returns to $O$ after 19 steps. $G$ **generates** the group and has **order** $n = 19$.

<!-- fig:ring -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 640" role="img" aria-label="The 19 multiples of G placed around a ring"><defs><marker id="ec-walk-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Adding G nineteen times visits every point once and returns to O</text><text x="24.0" y="50.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">The multiples kG on y² = x³ + 2x + 2 mod 17, with G = (5, 1)</text><circle cx="380" cy="340" r="220" style="fill:none;stroke:var(--border,#d0d7de);stroke-width:1.25"/><line x1="380" x2="380" y1="136" y2="306" style="stroke:var(--border,#d0d7de);stroke-dasharray:4 4"/><line x1="380" x2="380" y1="386" y2="544" style="stroke:var(--border,#d0d7de);stroke-dasharray:4 4"/><path d="M389.6 146.2 A194 194 0 0 1 433.8 153.6" marker-end="url(#ec-walk-arrow)" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="408.6" y="172.4" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">+G</text><circle cx="380" cy="120" r="7" style="fill:none;stroke:var(--text,#1f2328);stroke-width:1.5"/><text x="380.0" y="104.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">O = 0G = 19G</text><text x="380.0" y="332.0" font-size="15" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">order n = 19</text><text x="380.0" y="354.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">kG and (19 − k)G mirror</text><text x="380.0" y="370.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">each other: same x, opposite y</text><circle cx="451.4" cy="131.9" r="7" style="fill:var(--accent,#2f7d4f)"/><text x="466.6" y="120.8" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">1G</text><text x="466.6" y="135.8" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">(5, 1)</text><circle cx="515.1" cy="166.4" r="5" style="fill:var(--text,#1f2328)"/><text x="535.0" y="157.8" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">2G</text><text x="535.0" y="172.8" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">(6, 3)</text><circle cx="564.2" cy="219.7" r="5" style="fill:var(--text,#1f2328)"/><text x="587.6" y="214.9" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">3G</text><text x="587.6" y="229.9" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">(10, 6)</text><circle cx="593.3" cy="286.0" r="5" style="fill:var(--text,#1f2328)"/><text x="618.8" y="286.1" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">4G</text><text x="618.8" y="301.1" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">(3, 1)</text><circle cx="599.2" cy="358.2" r="5" style="fill:var(--text,#1f2328)"/><text x="625.2" y="363.5" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">5G</text><text x="625.2" y="378.5" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">(9, 16)</text><circle cx="581.5" cy="428.4" r="5" style="fill:var(--text,#1f2328)"/><text x="606.1" y="438.8" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">6G</text><text x="606.1" y="453.8" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">(16, 13)</text><circle cx="541.9" cy="489.0" r="5" style="fill:var(--text,#1f2328)"/><text x="563.6" y="503.8" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">7G</text><text x="563.6" y="518.8" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">(0, 6)</text><circle cx="484.7" cy="533.5" r="5" style="fill:var(--text,#1f2328)"/><text x="502.3" y="551.6" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">8G</text><text x="502.3" y="566.6" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">(13, 7)</text><circle cx="416.2" cy="557.0" r="5" style="fill:var(--text,#1f2328)"/><text x="418.8" y="576.8" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">9G</text><text x="418.8" y="591.8" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">(7, 6)</text><circle cx="343.8" cy="557.0" r="5" style="fill:var(--text,#1f2328)"/><text x="341.2" y="576.8" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">10G</text><text x="341.2" y="591.8" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">(7, 11)</text><circle cx="275.3" cy="533.5" r="5" style="fill:var(--text,#1f2328)"/><text x="257.7" y="551.6" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:600">11G</text><text x="257.7" y="566.6" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">(13, 10)</text><circle cx="218.1" cy="489.0" r="5" style="fill:var(--text,#1f2328)"/><text x="196.4" y="503.8" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:600">12G</text><text x="196.4" y="518.8" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">(0, 11)</text><circle cx="178.5" cy="428.4" r="5" style="fill:var(--text,#1f2328)"/><text x="153.9" y="438.8" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:600">13G</text><text x="153.9" y="453.8" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">(16, 4)</text><circle cx="160.8" cy="358.2" r="5" style="fill:var(--text,#1f2328)"/><text x="134.8" y="363.5" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:600">14G</text><text x="134.8" y="378.5" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">(9, 1)</text><circle cx="166.7" cy="286.0" r="5" style="fill:var(--text,#1f2328)"/><text x="141.2" y="286.1" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:600">15G</text><text x="141.2" y="301.1" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">(3, 16)</text><circle cx="195.8" cy="219.7" r="5" style="fill:var(--text,#1f2328)"/><text x="172.4" y="214.9" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:600">16G</text><text x="172.4" y="229.9" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">(10, 11)</text><circle cx="244.9" cy="166.4" r="5" style="fill:var(--text,#1f2328)"/><text x="225.0" y="157.8" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:600">17G</text><text x="225.0" y="172.8" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">(6, 14)</text><circle cx="308.6" cy="131.9" r="5" style="fill:var(--text,#1f2328)"/><text x="293.4" y="120.8" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:600">18G</text><text x="293.4" y="135.8" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">(5, 16)</text></svg><figcaption>Figure 14.1. Clockwise adds G. Points facing each other across the dashed line are negatives.</figcaption></figure>
<!-- /fig -->

This works so neatly because 19 is prime: in a group of prime order, every point except $O$ is a generator. Real curves are chosen so the group, or a large subgroup, has prime order for the same reason.

## Double-and-add

$kG$ means $G + G + \dots + G$, $k$ times. Adding one $G$ at a time takes $k - 1$ steps, hopeless when $k$ has 256 bits. Instead, read $k$ in binary from the top: **double** for every bit, and **add** $G$ when the bit is 1. That takes at most $2 \log_2 k$ steps.

Worked example: $13G$, with $13 = 1101_2$.

| Bit | Double | Add $G$? | Running total |
|---|---|---|---|
| 1 | $2 \cdot O = O$ | yes | $G = (5, 1)$ |
| 1 | $2G = (6, 3)$ | yes | $3G = (10, 6)$ |
| 0 | $6G = (16, 13)$ | no | $6G = (16, 13)$ |
| 1 | $12G = (0, 11)$ | yes | $13G = (16, 4)$ |

Seven group operations, one of them trivial, instead of twelve. For a 256-bit $k$ it is about 512 instead of $10^{77}$.

> **Timing leaks.** A 1 bit costs an extra addition, so a stopwatch can reveal $k$. Production code uses a constant-time method such as the Montgomery ladder.

## The discrete log problem

Given $G$ and $Q = kG$, finding $k$ is the **elliptic curve discrete logarithm problem** (ECDLP). On the toy curve you can simply walk all 19 multiples; nothing about $(16, 4)$ hints at 13.

The best general attacks, baby-step giant-step and Pollard's rho, take about $\sqrt{n}$ steps. For a 256-bit $n$ that is about $2^{128}$ operations: 128-bit security. RSA needs a 3072-bit modulus for the same level ([NIST SP 800-57](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf)).

| Security level | Curve size | RSA modulus |
|---|---|---|
| 128 bits | 256 bits | 3072 bits |
| 192 bits | 384 bits | 7680 bits |
| 256 bits | 512 bits | 15360 bits |

## In Python

```python
from ec import TOY, G, INF, fmt
print(fmt(TOY.mul(13, G)))             # (16, 4)

target, R = (16, 4), INF               # brute-force discrete log
for k in range(1, 20):
    R = TOY.add(R, G)
    if R == target:
        print(k)                       # 13
        break
```

## Try it

Watch double-and-add work bit by bit. Any curve and point will do; the defaults reproduce the table above.

<div id="ec3"></div>
