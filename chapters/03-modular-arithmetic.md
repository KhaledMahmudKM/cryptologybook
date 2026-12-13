# Modular Arithmetic

Public-key cryptography runs on arithmetic with remainders. Four tools carry almost all of it: the gcd, modular inverses, fast exponentiation and the Chinese remainder theorem.

## Remainders

$a \bmod n$ is the remainder when $a$ is divided by $n$, a number from $0$ to $n - 1$. Two numbers are **congruent mod n**, written $a \equiv b \pmod{n}$, when they leave the same remainder, that is, when $n$ divides $a - b$.

<!-- fig:clock -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 340" role="img" aria-label="Clock arithmetic mod 12"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Arithmetic mod 12 wraps around like a clock</text><circle cx="190" cy="190" r="120" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.5"/><text x="190.0" y="97.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">0</text><line x1="190.0" y1="70.0" x2="190.0" y2="78.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="239.0" y="110.1" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">1</text><line x1="250.0" y1="86.1" x2="246.0" y2="93.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="274.9" y="146.0" font-size="15" text-anchor="middle" style="fill:var(--accent,#2f7d4f);font-weight:700">2</text><line x1="293.9" y1="130.0" x2="287.0" y2="134.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="288.0" y="195.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">3</text><line x1="310.0" y1="190.0" x2="302.0" y2="190.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="274.9" y="244.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">4</text><line x1="293.9" y1="250.0" x2="287.0" y2="246.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="239.0" y="279.9" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">5</text><line x1="250.0" y1="293.9" x2="246.0" y2="287.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="190.0" y="293.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">6</text><line x1="190.0" y1="310.0" x2="190.0" y2="302.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="141.0" y="279.9" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">7</text><line x1="130.0" y1="293.9" x2="134.0" y2="287.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="105.1" y="244.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">8</text><line x1="86.1" y1="250.0" x2="93.0" y2="246.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="92.0" y="195.0" font-size="15" text-anchor="middle" style="fill:var(--accent,#2f7d4f);font-weight:700">9</text><line x1="70.0" y1="190.0" x2="78.0" y2="190.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="105.1" y="146.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">10</text><line x1="86.1" y1="130.0" x2="93.0" y2="134.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="141.0" y="110.1" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">11</text><line x1="130.0" y1="86.1" x2="134.0" y2="93.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><defs><marker id="p1-clock" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><path d="M56.0 190.0 A134 134 0 0 1 306.0 123.0" marker-end="url(#p1-clock)" style="stroke:var(--accent,#2f7d4f);stroke-width:2;fill:none"/><text x="190.0" y="195.0" font-size="15" text-anchor="middle" style="fill:var(--accent,#2f7d4f);font-weight:600">+5</text><text x="380.0" y="110.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">9 + 5 = 14</text><text x="570.0" y="110.0" font-size="13" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">≡ 2 (mod 12)</text><text x="380.0" y="154.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">17 mod 5</text><text x="570.0" y="154.0" font-size="13" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">= 2</text><text x="380.0" y="198.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">−3 mod 12</text><text x="570.0" y="198.0" font-size="13" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">= 9</text><text x="380.0" y="242.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">a ≡ b (mod n)</text><text x="570.0" y="242.0" font-size="13" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">n divides a − b</text></svg><figcaption>Figure 3.1. Working mod n keeps only the remainder after dividing by n.</figcaption></figure>
<!-- /fig -->

Addition, subtraction and multiplication all work mod $n$: reduce whenever you like and the answer is the same. Division is the interesting one.

> **Python note.** Python's `%` always returns a value from $0$ to $n - 1$ for positive $n$, even for negative input: `-3 % 12` is `9`. C and Java return `-3`.

## The gcd and Euclid's algorithm

The greatest common divisor is the largest number dividing both $a$ and $b$. Euclid's algorithm repeats one step, $\gcd(a, b) = \gcd(b, a \bmod b)$, until the remainder is 0.

**Worked example.** $\gcd(1071, 462)$:

| $a$ | $b$ | $a \bmod b$ |
|---|---|---|
| 1071 | 462 | 147 |
| 462 | 147 | 21 |
| 147 | 21 | 0 |

The last non-zero remainder is the gcd: 21. Euclid needs at most about $1.44 \log_2 b$ steps, so it is fast even for 2048-bit numbers.

## Inverses with extended Euclid

The inverse of $a$ mod $n$ is the $x$ with $a x \equiv 1 \pmod{n}$. It exists exactly when $\gcd(a, n) = 1$. Extended Euclid finds integers $x, y$ with

$$a x + n y = \gcd(a, n)$$

and when the gcd is 1, reducing mod $n$ leaves $a x \equiv 1$.

**Worked example.** The inverse of 17 mod 3120 (the RSA example of [Chapter 10](10-rsa.md)). Keep the quotient $q$ and track $x$ alongside each remainder; each new row is the row two above minus $q$ times the row above.

| $q$ | remainder | $x$ |
|---|---|---|
| | 3120 | 0 |
| | 17 | 1 |
| 183 | 9 | $0 - 183 \cdot 1 = -183$ |
| 1 | 8 | $1 - 1 \cdot (-183) = 184$ |
| 1 | 1 | $-183 - 1 \cdot 184 = -367$ |

So $17 \cdot (-367) \equiv 1$, and $-367 \bmod 3120 = 2753$. Check: $17 \cdot 2753 = 46801 = 15 \cdot 3120 + 1$.

```python
from nt import gcd, egcd, inverse
print(gcd(1071, 462))          # 21
print(egcd(17, 3120))          # (1, -367, 2)
print(inverse(17, 3120))       # 2753
print(pow(17, -1, 3120))       # Python 3.8+ built-in, same answer
```

## Fast exponentiation

Computing $a^e \bmod n$ by multiplying $e$ times is hopeless for a 2048-bit $e$. **Square-and-multiply** reads $e$ in binary: square for every bit, and also multiply by $a$ when the bit is 1. It takes at most $2 \log_2 e$ multiplications, and reducing mod $n$ after each keeps the numbers small.

<!-- fig:square-multiply -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 250" role="img" aria-label="Square and multiply"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">7¹³ mod 11 in four squarings and three multiplies</text><text x="24.0" y="50.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Read the exponent 13 = 1101 in binary from the left: square for each bit, multiply by 7 when the bit is 1</text><defs><marker id="p1-sm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><rect x="24.0" y="102.0" width="96" height="56" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="72.0" y="128.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">square</text><text x="72.0" y="144.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">1</text><text x="72.0" y="182.0" font-size="10.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">1² = 1 ≡ 1</text><rect x="126.0" y="102.0" width="96" height="56" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="174.0" y="128.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">× 7</text><text x="174.0" y="144.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">7</text><text x="174.0" y="182.0" font-size="10.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">1 · 7 = 7 ≡ 7</text><rect x="228.0" y="102.0" width="96" height="56" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="276.0" y="128.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">square</text><text x="276.0" y="144.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">5</text><text x="276.0" y="182.0" font-size="10.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">7² = 49 ≡ 5</text><rect x="330.0" y="102.0" width="96" height="56" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="378.0" y="128.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">× 7</text><text x="378.0" y="144.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">2</text><text x="378.0" y="182.0" font-size="10.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">5 · 7 = 35 ≡ 2</text><rect x="432.0" y="102.0" width="96" height="56" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="480.0" y="128.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">square</text><text x="480.0" y="144.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">4</text><text x="480.0" y="182.0" font-size="10.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">2² = 4 ≡ 4</text><rect x="534.0" y="102.0" width="96" height="56" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="582.0" y="128.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">square</text><text x="582.0" y="144.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">5</text><text x="582.0" y="182.0" font-size="10.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">4² = 16 ≡ 5</text><rect x="636.0" y="102.0" width="96" height="56" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="684.0" y="128.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">× 7</text><text x="684.0" y="144.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">2</text><text x="684.0" y="182.0" font-size="10.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">5 · 7 = 35 ≡ 2</text><text x="123.0" y="86.0" font-size="11.5" text-anchor="middle" style="fill:var(--accent,#2f7d4f);font-weight:600">bit 1</text><text x="327.0" y="86.0" font-size="11.5" text-anchor="middle" style="fill:var(--accent,#2f7d4f);font-weight:600">bit 1</text><text x="480.0" y="86.0" font-size="11.5" text-anchor="middle" style="fill:var(--accent,#2f7d4f);font-weight:600">bit 0</text><text x="633.0" y="86.0" font-size="11.5" text-anchor="middle" style="fill:var(--accent,#2f7d4f);font-weight:600">bit 1</text><text x="24.0" y="226.0" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:400">Result: 7¹³ mod 11 = 2. A 2048-bit exponent needs about 3000 steps, not 2²⁰⁴⁸.</text></svg><figcaption>Figure 3.2. Square-and-multiply: the same idea as double-and-add on elliptic curves.</figcaption></figure>
<!-- /fig -->

```python
from nt import modpow
print(modpow(7, 13, 11), pow(7, 13, 11))        # 2 2
big = pow(3, 2**4096 + 1, 2**2048 - 1)          # instant, despite the huge exponent
print(len(str(big)), "digits")
```

**Fermat's little theorem** gives a quick check. For a prime $p$ and any $a$ not divisible by $p$:

$$a^{p-1} \equiv 1 \pmod{p}$$

So $7^{10} \equiv 1 \pmod{11}$, and $7^{13} = 7^{10} \cdot 7^3 \equiv 343 \equiv 2$. It also gives inverses: $a^{-1} \equiv a^{p-2} \pmod{p}$.

## The Chinese remainder theorem

If you know $x$ mod several coprime moduli, you know $x$ mod their product. RSA uses this to decrypt about four times faster.

**Worked example.** Find $x$ with $x \equiv 2 \pmod 3$, $x \equiv 3 \pmod 5$, $x \equiv 2 \pmod 7$. Here $M = 105$.

| $m_i$ | $r_i$ | $M_i = M / m_i$ | $M_i^{-1} \bmod m_i$ | $r_i M_i M_i^{-1}$ |
|---|---|---|---|---|
| 3 | 2 | 35 | 2 | 140 |
| 5 | 3 | 21 | 1 | 63 |
| 7 | 2 | 15 | 1 | 30 |

Sum: $233 \bmod 105 = 23$. Check: $23 = 7 \cdot 3 + 2 = 4 \cdot 5 + 3 = 3 \cdot 7 + 2$.

```python
from nt import crt
print(crt([2, 3, 2], [3, 5, 7]))   # 23
```

## Try it

Compute a gcd, an inverse and a modular power at once. Inputs can be as large as you like.

<div id="calc-mod"></div>
