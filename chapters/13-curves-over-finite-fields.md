# Curves over Finite Fields

Cryptography needs exact, wrap-around arithmetic, not real numbers. So we keep the equation and the formulas, and do every calculation modulo a prime $p$.

## The same rules, mod p

$$y^2 \equiv x^3 + ax + b \pmod{p}$$

Coordinates are now whole numbers from $0$ to $p - 1$. Division becomes multiplication by a **modular inverse**: the number $w$ with $v \cdot w \equiv 1 \pmod{p}$. In Python that is `pow(v, -1, p)`.

Our toy curve for the rest of this part is

$$y^2 \equiv x^3 + 2x + 2 \pmod{17}$$

The smooth arc is gone. What remains is a scatter of 18 points plus $O$, 19 in all. The mirror symmetry survives, now about the line $y = 8.5$, because $-y \bmod 17$ is $17 - y$.

<!-- fig:points -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 712" role="img" aria-label="The 18 points of the toy curve mod 17 on a grid"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Over F₁₇ the curve becomes 18 scattered points plus O</text><text x="24.0" y="50.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">y² = x³ + 2x + 2 mod 17, each point labelled with its multiple of G = (5, 1)</text><line x1="120" x2="120" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="640" y2="640" style="stroke:var(--border,#d0d7de)"/><text x="120.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">0</text><text x="108.0" y="644.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">0</text><line x1="152" x2="152" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="608" y2="608" style="stroke:var(--border,#d0d7de)"/><text x="152.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">1</text><text x="108.0" y="612.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">1</text><line x1="184" x2="184" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="576" y2="576" style="stroke:var(--border,#d0d7de)"/><text x="184.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">2</text><text x="108.0" y="580.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">2</text><line x1="216" x2="216" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="544" y2="544" style="stroke:var(--border,#d0d7de)"/><text x="216.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">3</text><text x="108.0" y="548.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">3</text><line x1="248" x2="248" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="512" y2="512" style="stroke:var(--border,#d0d7de)"/><text x="248.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">4</text><text x="108.0" y="516.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">4</text><line x1="280" x2="280" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="480" y2="480" style="stroke:var(--border,#d0d7de)"/><text x="280.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">5</text><text x="108.0" y="484.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">5</text><line x1="312" x2="312" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="448" y2="448" style="stroke:var(--border,#d0d7de)"/><text x="312.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">6</text><text x="108.0" y="452.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">6</text><line x1="344" x2="344" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="416" y2="416" style="stroke:var(--border,#d0d7de)"/><text x="344.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">7</text><text x="108.0" y="420.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">7</text><line x1="376" x2="376" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="384" y2="384" style="stroke:var(--border,#d0d7de)"/><text x="376.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">8</text><text x="108.0" y="388.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">8</text><line x1="408" x2="408" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="352" y2="352" style="stroke:var(--border,#d0d7de)"/><text x="408.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">9</text><text x="108.0" y="356.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">9</text><line x1="440" x2="440" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="320" y2="320" style="stroke:var(--border,#d0d7de)"/><text x="440.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">10</text><text x="108.0" y="324.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">10</text><line x1="472" x2="472" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="288" y2="288" style="stroke:var(--border,#d0d7de)"/><text x="472.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">11</text><text x="108.0" y="292.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">11</text><line x1="504" x2="504" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="256" y2="256" style="stroke:var(--border,#d0d7de)"/><text x="504.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">12</text><text x="108.0" y="260.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">12</text><line x1="536" x2="536" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="224" y2="224" style="stroke:var(--border,#d0d7de)"/><text x="536.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">13</text><text x="108.0" y="228.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">13</text><line x1="568" x2="568" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="192" y2="192" style="stroke:var(--border,#d0d7de)"/><text x="568.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">14</text><text x="108.0" y="196.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">14</text><line x1="600" x2="600" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="160" y2="160" style="stroke:var(--border,#d0d7de)"/><text x="600.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">15</text><text x="108.0" y="164.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">15</text><line x1="632" x2="632" y1="128" y2="640" style="stroke:var(--border,#d0d7de)"/><line x1="120" x2="632" y1="128" y2="128" style="stroke:var(--border,#d0d7de)"/><text x="632.0" y="662.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">16</text><text x="108.0" y="132.0" font-size="11.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">16</text><text x="376.0" y="688.0" font-size="13" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">x</text><text x="76.0" y="388.0" font-size="13" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">y</text><line x1="120" x2="632" y1="368.0" y2="368.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;stroke-dasharray:6 4"/><text x="644.0" y="364.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">mirror</text><text x="644.0" y="379.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">y = 8.5</text><circle cx="280" cy="608" r="7" style="fill:var(--accent,#2f7d4f)"/><text x="289.0" y="600.0" font-size="11.5" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">1G</text><circle cx="312" cy="544" r="5" style="fill:var(--text,#1f2328)"/><text x="321.0" y="536.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">2G</text><circle cx="440" cy="448" r="5" style="fill:var(--text,#1f2328)"/><text x="449.0" y="440.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">3G</text><circle cx="216" cy="608" r="5" style="fill:var(--text,#1f2328)"/><text x="225.0" y="600.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">4G</text><circle cx="408" cy="128" r="5" style="fill:var(--text,#1f2328)"/><text x="417.0" y="120.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">5G</text><circle cx="632" cy="224" r="5" style="fill:var(--text,#1f2328)"/><text x="641.0" y="216.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">6G</text><circle cx="120" cy="448" r="5" style="fill:var(--text,#1f2328)"/><text x="129.0" y="440.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">7G</text><circle cx="536" cy="416" r="5" style="fill:var(--text,#1f2328)"/><text x="545.0" y="408.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">8G</text><circle cx="344" cy="448" r="5" style="fill:var(--text,#1f2328)"/><text x="353.0" y="440.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">9G</text><circle cx="344" cy="288" r="5" style="fill:var(--text,#1f2328)"/><text x="353.0" y="280.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">10G</text><circle cx="536" cy="320" r="5" style="fill:var(--text,#1f2328)"/><text x="545.0" y="312.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">11G</text><circle cx="120" cy="288" r="5" style="fill:var(--text,#1f2328)"/><text x="129.0" y="280.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">12G</text><circle cx="632" cy="512" r="5" style="fill:var(--text,#1f2328)"/><text x="641.0" y="504.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">13G</text><circle cx="408" cy="608" r="5" style="fill:var(--text,#1f2328)"/><text x="417.0" y="600.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">14G</text><circle cx="216" cy="128" r="5" style="fill:var(--text,#1f2328)"/><text x="225.0" y="120.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">15G</text><circle cx="440" cy="288" r="5" style="fill:var(--text,#1f2328)"/><text x="449.0" y="280.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">16G</text><circle cx="312" cy="192" r="5" style="fill:var(--text,#1f2328)"/><text x="321.0" y="184.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">17G</text><circle cx="280" cy="128" r="5" style="fill:var(--text,#1f2328)"/><text x="289.0" y="120.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">18G</text></svg><figcaption>Figure 13.1. The toy curve's points. Each column holds zero or two points, mirrored about y = 8.5.</figcaption></figure>
<!-- /fig -->

## Finding the points

For each $x$, compute the right-hand side and ask which $y$ square to it. Only these nine values of $x$ give a square; the other eight have no points.

| $x$ | $x^3 + 2x + 2 \bmod 17$ | $y$ with $y^2 \equiv$ that | Points |
|---|---|---|---|
| 0 | 2 | 6, 11 | (0, 6), (0, 11) |
| 3 | 1 | 1, 16 | (3, 1), (3, 16) |
| 5 | 1 | 1, 16 | (5, 1), (5, 16) |
| 6 | 9 | 3, 14 | (6, 3), (6, 14) |
| 7 | 2 | 6, 11 | (7, 6), (7, 11) |
| 9 | 1 | 1, 16 | (9, 1), (9, 16) |
| 10 | 2 | 6, 11 | (10, 6), (10, 11) |
| 13 | 15 | 7, 10 | (13, 7), (13, 10) |
| 16 | 16 | 4, 13 | (16, 4), (16, 13) |

> **Hasse's theorem.** A curve over $\mathbb{F}_p$ has $N$ points, $O$ included, with $|N - (p + 1)| \le 2\sqrt{p}$. For $p = 17$ that allows 10 to 26; we found 19. Roughly half of all $x$ give a square, so $N$ lands near $p$.

## Worked examples

**Addition.** $P = (5, 1)$ and $Q = (6, 3)$, all mod 17:

| Step | Computation | Result |
|---|---|---|
| Slope | $(3 - 1) \cdot (6 - 5)^{-1} = 2 \cdot 1$ | $\lambda = 2$ |
| $x_3$ | $2^2 - 5 - 6 = -7$ | $10$ |
| $y_3$ | $2 \cdot (5 - 10) - 1 = -11$ | $6$ |

$P + Q = (10, 6)$. Check: $10^3 + 20 + 2 = 1022 \equiv 2$ and $6^2 = 36 \equiv 2$.

**Doubling.** $G = (5, 1)$. The slope needs $2^{-1} \bmod 17 = 9$, since $2 \cdot 9 = 18 \equiv 1$.

| Step | Computation | Result |
|---|---|---|
| Slope | $(3 \cdot 25 + 2) \cdot 9 = 693$ | $\lambda = 13$ |
| $x_3$ | $13^2 - 5 - 5 = 159$ | $6$ |
| $y_3$ | $13 \cdot (5 - 6) - 1 = -14$ | $3$ |

$2G = (6, 3)$, which is the $Q$ above. So the addition example computed $G + 2G = 3G = (10, 6)$.

## In Python

```python
from ec import TOY, fmt
print(len(TOY.points()) + 1)            # 19
print(fmt(TOY.add((5, 1), (6, 3))))     # (10, 6)
print(fmt(TOY.add((5, 1), (5, 1))))     # (6, 3)
```

## Try it

List the points of any small curve, then add two of them. Try a non-prime $p$ such as 15 to see the inverse fail.

<div id="ec2a"></div>

<div id="ec2b"></div>
