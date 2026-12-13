# Elliptic Curves and Point Addition

An elliptic curve is the set of points that satisfy one cubic equation, and its magic is that two points on it can be *added* to give a third. That addition is the engine of modern public-key cryptography.

## The equation

For cryptography we use the short Weierstrass form:

$$y^2 = x^3 + ax + b$$

The numbers $a$ and $b$ pick the curve. One condition, $4a^3 + 27b^2 \ne 0$, rules out curves with a cusp or a self-crossing, where addition breaks down.

Three facts about the shape matter for everything that follows:

- **It is symmetric about the x-axis.** If $(x, y)$ is on the curve, so is $(x, -y)$, because only $y^2$ appears.
- **A straight line meets it at most three times.** So a line through two points of the curve hits exactly one more, counting a tangent twice.
- **It has one or two pieces.** One smooth arc when $x^3 + ax + b$ has one real root, an arc plus an oval when it has three.

We'll use the curve $y^2 = x^3 - x + 1$ throughout this chapter. At $x = 0$, $1$ and $-1$ the right-hand side is $1$, so $(0, \pm 1)$, $(1, \pm 1)$ and $(-1, \pm 1)$ are all on it.

## Chord and tangent

To add $P$ and $Q$: draw the line through them, find the third point where it meets the curve, and reflect that point across the x-axis. To double a point, $P + P$, use the tangent line at $P$.

<!-- fig:chord-tangent -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 464" role="img" aria-label="Chord and tangent rule on y squared = x cubed minus x plus 1"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Draw a line, find the third point, reflect it</text><text x="24.0" y="50.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">The curve y² = x³ − x + 1 over the real numbers</text><g transform="translate(24,0)"><line x1="20" x2="336" y1="248" y2="248" style="stroke:var(--border,#d0d7de)"/><line x1="161.4" x2="161.4" y1="84" y2="412" style="stroke:var(--border,#d0d7de)"/><path d="M327.7,94.5 L323.1,101.1 L318.5,107.6 L314.0,113.8 L309.6,119.9 L305.1,125.8 L300.7,131.6 L296.4,137.1 L292.0,142.5 L287.8,147.7 L283.5,152.7 L279.3,157.5 L275.2,162.1 L271.0,166.5 L266.9,170.7 L262.9,174.7 L258.9,178.4 L254.9,181.9 L251.0,185.2 L247.1,188.2 L243.2,190.9 L239.4,193.4 L235.6,195.5 L231.9,197.4 L228.2,199.0 L224.5,200.2 L220.9,201.2 L217.3,201.9 L213.7,202.3 L210.2,202.5 L206.7,202.4 L203.3,202.2 L199.9,201.7 L196.5,201.1 L193.2,200.4 L189.9,199.6 L186.7,198.7 L183.5,197.7 L180.3,196.6 L177.2,195.6 L174.1,194.5 L171.0,193.4 L168.0,192.4 L165.0,191.3 L162.1,190.3 L159.2,189.3 L156.3,188.3 L153.5,187.3 L150.7,186.5 L148.0,185.6 L145.3,184.8 L142.6,184.1 L140.0,183.4 L137.4,182.8 L134.8,182.2 L132.3,181.7 L129.8,181.2 L127.4,180.9 L125.0,180.5 L122.6,180.2 L120.3,180.0 L118.0,179.9 L115.8,179.8 L113.6,179.7 L111.4,179.8 L109.3,179.8 L107.2,180.0 L105.1,180.2 L103.1,180.4 L101.1,180.8 L99.2,181.1 L97.3,181.5 L95.4,182.0 L93.6,182.5 L91.8,183.1 L90.1,183.7 L88.4,184.4 L86.7,185.2 L85.1,185.9 L83.5,186.8 L81.9,187.6 L80.4,188.5 L78.9,189.5 L77.5,190.5 L76.1,191.6 L74.7,192.6 L73.4,193.8 L72.1,194.9 L70.9,196.1 L69.7,197.4 L68.5,198.7 L67.4,200.0 L66.3,201.3 L65.2,202.7 L64.2,204.1 L63.2,205.6 L62.3,207.0 L61.4,208.5 L60.5,210.0 L59.7,211.6 L58.9,213.2 L58.1,214.8 L57.4,216.4 L56.8,218.0 L56.1,219.7 L55.5,221.4 L55.0,223.1 L54.5,224.8 L54.0,226.5 L53.5,228.2 L53.1,230.0 L52.8,231.8 L52.4,233.5 L52.1,235.3 L51.9,237.1 L51.7,238.9 L51.5,240.7 L51.4,242.5 L51.3,244.4 L51.2,246.2 L51.2,248.0 L51.2,248.0 L51.2,249.8 L51.3,251.6 L51.4,253.5 L51.5,255.3 L51.7,257.1 L51.9,258.9 L52.1,260.7 L52.4,262.5 L52.8,264.2 L53.1,266.0 L53.5,267.8 L54.0,269.5 L54.5,271.2 L55.0,272.9 L55.5,274.6 L56.1,276.3 L56.8,278.0 L57.4,279.6 L58.1,281.2 L58.9,282.8 L59.7,284.4 L60.5,286.0 L61.4,287.5 L62.3,289.0 L63.2,290.4 L64.2,291.9 L65.2,293.3 L66.3,294.7 L67.4,296.0 L68.5,297.3 L69.7,298.6 L70.9,299.9 L72.1,301.1 L73.4,302.2 L74.7,303.4 L76.1,304.4 L77.5,305.5 L78.9,306.5 L80.4,307.5 L81.9,308.4 L83.5,309.2 L85.1,310.1 L86.7,310.8 L88.4,311.6 L90.1,312.3 L91.8,312.9 L93.6,313.5 L95.4,314.0 L97.3,314.5 L99.2,314.9 L101.1,315.2 L103.1,315.6 L105.1,315.8 L107.2,316.0 L109.3,316.2 L111.4,316.2 L113.6,316.3 L115.8,316.2 L118.0,316.1 L120.3,316.0 L122.6,315.8 L125.0,315.5 L127.4,315.1 L129.8,314.8 L132.3,314.3 L134.8,313.8 L137.4,313.2 L140.0,312.6 L142.6,311.9 L145.3,311.2 L148.0,310.4 L150.7,309.5 L153.5,308.7 L156.3,307.7 L159.2,306.7 L162.1,305.7 L165.0,304.7 L168.0,303.6 L171.0,302.6 L174.1,301.5 L177.2,300.4 L180.3,299.4 L183.5,298.3 L186.7,297.3 L189.9,296.4 L193.2,295.6 L196.5,294.9 L199.9,294.3 L203.3,293.8 L206.7,293.6 L210.2,293.5 L213.7,293.7 L217.3,294.1 L220.9,294.8 L224.5,295.8 L228.2,297.0 L231.9,298.6 L235.6,300.5 L239.4,302.6 L243.2,305.1 L247.1,307.8 L251.0,310.8 L254.9,314.1 L258.9,317.6 L262.9,321.3 L266.9,325.3 L271.0,329.5 L275.2,333.9 L279.3,338.5 L283.5,343.3 L287.8,348.3 L292.0,353.5 L296.4,358.9 L300.7,364.4 L305.1,370.2 L309.6,376.1 L314.0,382.2 L318.5,388.4 L323.1,394.9 L327.7,401.5" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:2"/><line x1="20.0" y1="190.0" x2="336.0" y2="190.0" style="stroke:var(--accent,#2f7d4f);stroke-width:1.75"/><line x1="244.5" y1="190.0" x2="244.5" y2="306.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;stroke-dasharray:4 4"/><circle cx="78.2" cy="190.0" r="5" style="fill:var(--text,#1f2328)"/><circle cx="161.4" cy="190.0" r="5" style="fill:var(--text,#1f2328)"/><circle cx="244.5" cy="190.0" r="5" style="fill:none;stroke:var(--text,#1f2328);stroke-width:1.5"/><circle cx="244.5" cy="306.0" r="6.5" style="fill:var(--accent,#2f7d4f);stroke:var(--accent,#2f7d4f);stroke-width:1.5"/><text x="20.0" y="80.0" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Chord: P + Q</text><text x="78.2" y="178.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">P (−1, 1)</text><text x="167.4" y="178.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">Q (0, 1)</text><text x="256.5" y="212.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">third (1, 1)</text><text x="252.5" y="238.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">reflect</text><text x="256.5" y="311.0" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">P + Q = (1, −1)</text><text x="20.0" y="444.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">The line y = 1 meets the curve at x = −1, 0 and 1</text></g><g transform="translate(400,0)"><line x1="20" x2="336" y1="248" y2="248" style="stroke:var(--border,#d0d7de)"/><line x1="161.4" x2="161.4" y1="84" y2="412" style="stroke:var(--border,#d0d7de)"/><path d="M327.7,94.5 L323.1,101.1 L318.5,107.6 L314.0,113.8 L309.6,119.9 L305.1,125.8 L300.7,131.6 L296.4,137.1 L292.0,142.5 L287.8,147.7 L283.5,152.7 L279.3,157.5 L275.2,162.1 L271.0,166.5 L266.9,170.7 L262.9,174.7 L258.9,178.4 L254.9,181.9 L251.0,185.2 L247.1,188.2 L243.2,190.9 L239.4,193.4 L235.6,195.5 L231.9,197.4 L228.2,199.0 L224.5,200.2 L220.9,201.2 L217.3,201.9 L213.7,202.3 L210.2,202.5 L206.7,202.4 L203.3,202.2 L199.9,201.7 L196.5,201.1 L193.2,200.4 L189.9,199.6 L186.7,198.7 L183.5,197.7 L180.3,196.6 L177.2,195.6 L174.1,194.5 L171.0,193.4 L168.0,192.4 L165.0,191.3 L162.1,190.3 L159.2,189.3 L156.3,188.3 L153.5,187.3 L150.7,186.5 L148.0,185.6 L145.3,184.8 L142.6,184.1 L140.0,183.4 L137.4,182.8 L134.8,182.2 L132.3,181.7 L129.8,181.2 L127.4,180.9 L125.0,180.5 L122.6,180.2 L120.3,180.0 L118.0,179.9 L115.8,179.8 L113.6,179.7 L111.4,179.8 L109.3,179.8 L107.2,180.0 L105.1,180.2 L103.1,180.4 L101.1,180.8 L99.2,181.1 L97.3,181.5 L95.4,182.0 L93.6,182.5 L91.8,183.1 L90.1,183.7 L88.4,184.4 L86.7,185.2 L85.1,185.9 L83.5,186.8 L81.9,187.6 L80.4,188.5 L78.9,189.5 L77.5,190.5 L76.1,191.6 L74.7,192.6 L73.4,193.8 L72.1,194.9 L70.9,196.1 L69.7,197.4 L68.5,198.7 L67.4,200.0 L66.3,201.3 L65.2,202.7 L64.2,204.1 L63.2,205.6 L62.3,207.0 L61.4,208.5 L60.5,210.0 L59.7,211.6 L58.9,213.2 L58.1,214.8 L57.4,216.4 L56.8,218.0 L56.1,219.7 L55.5,221.4 L55.0,223.1 L54.5,224.8 L54.0,226.5 L53.5,228.2 L53.1,230.0 L52.8,231.8 L52.4,233.5 L52.1,235.3 L51.9,237.1 L51.7,238.9 L51.5,240.7 L51.4,242.5 L51.3,244.4 L51.2,246.2 L51.2,248.0 L51.2,248.0 L51.2,249.8 L51.3,251.6 L51.4,253.5 L51.5,255.3 L51.7,257.1 L51.9,258.9 L52.1,260.7 L52.4,262.5 L52.8,264.2 L53.1,266.0 L53.5,267.8 L54.0,269.5 L54.5,271.2 L55.0,272.9 L55.5,274.6 L56.1,276.3 L56.8,278.0 L57.4,279.6 L58.1,281.2 L58.9,282.8 L59.7,284.4 L60.5,286.0 L61.4,287.5 L62.3,289.0 L63.2,290.4 L64.2,291.9 L65.2,293.3 L66.3,294.7 L67.4,296.0 L68.5,297.3 L69.7,298.6 L70.9,299.9 L72.1,301.1 L73.4,302.2 L74.7,303.4 L76.1,304.4 L77.5,305.5 L78.9,306.5 L80.4,307.5 L81.9,308.4 L83.5,309.2 L85.1,310.1 L86.7,310.8 L88.4,311.6 L90.1,312.3 L91.8,312.9 L93.6,313.5 L95.4,314.0 L97.3,314.5 L99.2,314.9 L101.1,315.2 L103.1,315.6 L105.1,315.8 L107.2,316.0 L109.3,316.2 L111.4,316.2 L113.6,316.3 L115.8,316.2 L118.0,316.1 L120.3,316.0 L122.6,315.8 L125.0,315.5 L127.4,315.1 L129.8,314.8 L132.3,314.3 L134.8,313.8 L137.4,313.2 L140.0,312.6 L142.6,311.9 L145.3,311.2 L148.0,310.4 L150.7,309.5 L153.5,308.7 L156.3,307.7 L159.2,306.7 L162.1,305.7 L165.0,304.7 L168.0,303.6 L171.0,302.6 L174.1,301.5 L177.2,300.4 L180.3,299.4 L183.5,298.3 L186.7,297.3 L189.9,296.4 L193.2,295.6 L196.5,294.9 L199.9,294.3 L203.3,293.8 L206.7,293.6 L210.2,293.5 L213.7,293.7 L217.3,294.1 L220.9,294.8 L224.5,295.8 L228.2,297.0 L231.9,298.6 L235.6,300.5 L239.4,302.6 L243.2,305.1 L247.1,307.8 L251.0,310.8 L254.9,314.1 L258.9,317.6 L262.9,321.3 L266.9,325.3 L271.0,329.5 L275.2,333.9 L279.3,338.5 L283.5,343.3 L287.8,348.3 L292.0,353.5 L296.4,358.9 L300.7,364.4 L305.1,370.2 L309.6,376.1 L314.0,382.2 L318.5,388.4 L323.1,394.9 L327.7,401.5" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:2"/><line x1="20.0" y1="346.6" x2="336.0" y2="126.2" style="stroke:var(--accent,#2f7d4f);stroke-width:1.75"/><line x1="78.2" y1="306.0" x2="78.2" y2="190.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;stroke-dasharray:4 4"/><circle cx="244.5" cy="190.0" r="5" style="fill:var(--text,#1f2328)"/><circle cx="78.2" cy="306.0" r="5" style="fill:none;stroke:var(--text,#1f2328);stroke-width:1.5"/><circle cx="78.2" cy="190.0" r="6.5" style="fill:var(--accent,#2f7d4f);stroke:var(--accent,#2f7d4f);stroke-width:1.5"/><text x="20.0" y="80.0" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Tangent: 2P</text><text x="256.5" y="208.0" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:400">P (1, 1)</text><text x="90.2" y="340.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">third (−1, −1)</text><text x="86.2" y="238.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">reflect</text><text x="78.2" y="176.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">2P = (−1, 1)</text><text x="20.0" y="444.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">The tangent y = x touches at P and crosses at (−1, −1)</text></g></svg><figcaption>Figure 12.1. Adding points with a chord (left) and doubling with a tangent (right).</figcaption></figure>
<!-- /fig -->

If $Q$ is the mirror image of $P$, the line is vertical and meets no third point. We say it meets the **point at infinity** $O$, and set $P + (-P) = O$. $O$ acts like zero: $P + O = P$.

> **Why reflect?** Without the reflection, the rule would not be associative: $(P + Q) + R$ would differ from $P + (Q + R)$. With it, the points form a group, which is what cryptography needs. The proof is long; the [appendix](a1-appendix-code-test-vectors-exercises.md) has you check it by brute force instead.

## The formulas

With $P = (x_1, y_1)$ and $Q = (x_2, y_2)$, first find the slope $\lambda$. For a chord ($P \ne Q$) and for a tangent ($P = Q$):

$$\lambda = \frac{y_2 - y_1}{x_2 - x_1} \qquad\qquad \lambda = \frac{3x_1^2 + a}{2y_1}$$

Then $P + Q = (x_3, y_3)$ with

$$x_3 = \lambda^2 - x_1 - x_2 \qquad\qquad y_3 = \lambda(x_1 - x_3) - y_1$$

## Worked examples

**Chord.** Take $P = (-1, 1)$ and $Q = (0, 1)$, with $a = -1$.

| Step | Computation | Result |
|---|---|---|
| Slope | $(1 - 1) / (0 - (-1))$ | $\lambda = 0$ |
| $x_3$ | $0^2 - (-1) - 0$ | $1$ |
| $y_3$ | $0 \cdot (-1 - 1) - 1$ | $-1$ |

So $P + Q = (1, -1)$: the line $y = 1$ meets the curve again at $(1, 1)$, which reflects to $(1, -1)$.

**Tangent.** Take $P = (1, 1)$.

| Step | Computation | Result |
|---|---|---|
| Slope | $(3 \cdot 1 + (-1)) / (2 \cdot 1)$ | $\lambda = 1$ |
| $x_3$ | $1^2 - 1 - 1$ | $-1$ |
| $y_3$ | $1 \cdot (1 - (-1)) - 1$ | $1$ |

So $2P = (-1, 1)$: the tangent $y = x$ crosses the curve at $(-1, -1)$, which reflects to $(-1, 1)$.

## In Python

```python
from ec import add_real
print(add_real(-1, (-1, 1), (0, 1)))   # ((1.0, -1.0), 0.0)   point, slope
print(add_real(-1, (1, 1), (1, 1)))    # ((-1.0, 1.0), 1.0)
```

## Try it

Pick a curve and two x-values; the calculator takes the upper point at each and adds them. Set both x-values equal to double a point.

<div id="ec1"></div>
