# Attacks on Discrete Log and Factoring

Public-key parameters are sized by the best attacks against them. This chapter runs those attacks at toy sizes, so you can see why 2048-bit RSA and 256-bit curves are the minimum, and why badly chosen parameters fail long before that.

## Generic discrete-log attacks

These work in any group, including elliptic curves.

**Brute force** tries $g^1, g^2, \dots$ until it hits $h$: $n$ steps for a group of order $n$.

**Baby-step giant-step** (Shanks, 1971) writes the unknown $x = im + j$ with $m = \lceil \sqrt{n} \rceil$. Store all baby steps $g^j$ in a table, then take giant steps $h \cdot g^{-im}$ until one lands in the table.

<!-- fig:bsgs -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 210" role="img" aria-label="Baby-step giant-step"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Baby-step giant-step: meet in the middle in about 2√n steps</text><text x="24.0" y="50.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">To find x < 100: store g⁰ … g⁹ (baby steps), then step from h backwards by g¹⁰ until you land in the table</text><line x1="40.0" y1="120.0" x2="720.0" y2="120.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="40.0" y1="115.0" x2="40.0" y2="125.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="40.0" y="142.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">0</text><line x1="108.0" y1="115.0" x2="108.0" y2="125.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="108.0" y="142.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">10</text><line x1="176.0" y1="115.0" x2="176.0" y2="125.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="176.0" y="142.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">20</text><line x1="244.0" y1="115.0" x2="244.0" y2="125.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="244.0" y="142.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">30</text><line x1="312.0" y1="115.0" x2="312.0" y2="125.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="312.0" y="142.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">40</text><line x1="380.0" y1="115.0" x2="380.0" y2="125.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="380.0" y="142.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">50</text><line x1="448.0" y1="115.0" x2="448.0" y2="125.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="448.0" y="142.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">60</text><line x1="516.0" y1="115.0" x2="516.0" y2="125.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="516.0" y="142.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">70</text><line x1="584.0" y1="115.0" x2="584.0" y2="125.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="584.0" y="142.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">80</text><line x1="652.0" y1="115.0" x2="652.0" y2="125.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="652.0" y="142.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">90</text><line x1="720.0" y1="115.0" x2="720.0" y2="125.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="720.0" y="142.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">100</text><circle cx="40.0" cy="120" r="4" style="fill:var(--accent,#2f7d4f)"/><circle cx="46.8" cy="120" r="4" style="fill:var(--accent,#2f7d4f)"/><circle cx="53.6" cy="120" r="4" style="fill:var(--accent,#2f7d4f)"/><circle cx="60.4" cy="120" r="4" style="fill:var(--accent,#2f7d4f)"/><circle cx="67.2" cy="120" r="4" style="fill:var(--accent,#2f7d4f)"/><circle cx="74.0" cy="120" r="4" style="fill:var(--accent,#2f7d4f)"/><circle cx="80.8" cy="120" r="4" style="fill:var(--accent,#2f7d4f)"/><circle cx="87.6" cy="120" r="4" style="fill:var(--accent,#2f7d4f)"/><circle cx="94.4" cy="120" r="4" style="fill:var(--accent,#2f7d4f)"/><circle cx="101.2" cy="120" r="4" style="fill:var(--accent,#2f7d4f)"/><defs><marker id="p3-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--accent,#2f7d4f)"/></marker></defs><circle cx="536.4" cy="120" r="6" style="fill:none;stroke:var(--text,#1f2328);stroke-width:2"/><text x="536.4" y="80.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">h = g^73</text><path d="M536.4 112 Q 502.4 90 468.4 110" marker-end="url(#p3-b)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M468.4 112 Q 434.4 90 400.4 110" marker-end="url(#p3-b)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M400.4 112 Q 366.4 90 332.4 110" marker-end="url(#p3-b)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M332.4 112 Q 298.4 90 264.4 110" marker-end="url(#p3-b)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M264.4 112 Q 230.4 90 196.4 110" marker-end="url(#p3-b)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M196.4 112 Q 162.4 90 128.4 110" marker-end="url(#p3-b)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M128.4 112 Q 94.4 90 60.4 110" marker-end="url(#p3-b)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="60.4" y="166.0" font-size="12" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">lands on baby step 3 after 7 giant steps: x = 7·10 + 3 = 73</text><text x="40.0" y="190.0" font-size="11.5" text-anchor="start" style="fill:var(--accent,#2f7d4f);font-weight:600">baby steps (stored)</text></svg><figcaption>Figure 11.1. Time and memory both about √n: for n = 2²⁵⁶ that is 2¹²⁸, out of reach.</figcaption></figure>
<!-- /fig -->

```python
from attacks import dlog_brute, bsgs
import time
p, g = 1000003, 2
h = pow(g, 777777, p)
t = time.perf_counter(); x1 = dlog_brute(g, h, p); t1 = time.perf_counter() - t
t = time.perf_counter(); x2 = bsgs(g, h, p);       t2 = time.perf_counter() - t
print(x1, x2, f"brute {t1:.3f} s, BSGS {t2:.4f} s")
```

**Pollard's rho for logs** gets the same $\sqrt{n}$ time with almost no memory, and it is what record elliptic-curve computations use. For a group of order $2^{256}$, $\sqrt{n} = 2^{128}$: that is where "256-bit curve, 128-bit security" comes from.

## Pohlig–Hellman: why the group order matters

If the group order $n$ factors into small primes, the discrete log splits into small logs, one per prime power, glued together with CRT. The cost depends on the *largest prime factor* of $n$, not on $n$.

**Worked example.** $p = 8101$, so $p - 1 = 8100 = 2^2 \cdot 3^4 \cdot 5^2$. The largest piece is $81$, so finding any log mod 8101 takes a few BSGS runs of size $\sqrt{81} = 9$.

```python
from attacks import pohlig_hellman
p, g = 8101, 6
h = pow(g, 7531, p)
print(pohlig_hellman(g, h, p, {2: 2, 3: 4, 5: 2}))   # 7531
```

This is why Diffie–Hellman uses safe primes $p = 2q + 1$, and why elliptic curves are chosen with a large prime group order.

## Index calculus and the number field sieve

For $\mathbb{Z}_p^*$ and for factoring there are much faster, **sub-exponential** methods. They collect many relations among small primes and solve a huge linear system. The best, the **general number field sieve**, runs in roughly

$$\exp\left(1.92 (\ln n)^{1/3} (\ln \ln n)^{2/3}\right)$$

which grows far more slowly than $\sqrt{n}$. That is why RSA and classic Diffie–Hellman need 3072-bit numbers for 128-bit security while curves need only 256 bits: no index-calculus method is known for well-chosen elliptic curves. The public record is the factoring of the 829-bit RSA-250 challenge in 2020.

## Factoring attacks you can run

**Pollard's rho** finds a factor $p$ of $n$ in about $\sqrt{p}$ steps by iterating $x \mapsto x^2 + 1 \bmod n$ until two values collide mod $p$, which shows up as a gcd.

<!-- fig:rho -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 512" role="img" aria-label="Pollard rho shape"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Pollard's ρ: x → x² + 1 mod 101 runs into a cycle</text><text x="24.0" y="50.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Starting at 2: a tail of 8 steps, then a cycle of length 9. Found from n = 10403 without knowing 101</text><defs><marker id="p3-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><line x1="380.0" y1="462.0" x2="380.0" y2="458.0" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="380.0" y1="430.0" x2="380.0" y2="426.0" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="380.0" y1="398.0" x2="380.0" y2="394.0" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="380.0" y1="366.0" x2="380.0" y2="362.0" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="380.0" y1="334.0" x2="380.0" y2="330.0" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="380.0" y1="302.0" x2="380.0" y2="298.0" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="380.0" y1="270.0" x2="380.0" y2="266.0" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="380.0" y1="238.0" x2="380.0" y2="234.0" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="366.8" y1="215.2" x2="348.2" y2="208.4" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="328.0" y1="191.5" x2="318.1" y2="174.3" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="313.5" y1="148.4" x2="316.9" y2="128.8" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="330.1" y1="106.0" x2="345.3" y2="93.2" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="370.1" y1="84.2" x2="389.9" y2="84.2" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="414.7" y1="93.2" x2="429.9" y2="106.0" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="443.1" y1="128.8" x2="446.5" y2="148.4" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="441.9" y1="174.3" x2="432.0" y2="191.5" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="411.8" y1="208.4" x2="393.2" y2="215.2" marker-end="url(#p3-r)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><circle cx="380.0" cy="476.0" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--text-dim,#59636e);stroke-width:1.5"/><text x="380.0" y="480.0" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">2</text><circle cx="380.0" cy="444.0" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--text-dim,#59636e);stroke-width:1.5"/><text x="380.0" y="448.0" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">5</text><circle cx="380.0" cy="412.0" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--text-dim,#59636e);stroke-width:1.5"/><text x="380.0" y="416.0" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">26</text><circle cx="380.0" cy="380.0" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--text-dim,#59636e);stroke-width:1.5"/><text x="380.0" y="384.0" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">71</text><circle cx="380.0" cy="348.0" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--text-dim,#59636e);stroke-width:1.5"/><text x="380.0" y="352.0" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">93</text><circle cx="380.0" cy="316.0" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--text-dim,#59636e);stroke-width:1.5"/><text x="380.0" y="320.0" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">65</text><circle cx="380.0" cy="284.0" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--text-dim,#59636e);stroke-width:1.5"/><text x="380.0" y="288.0" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">85</text><circle cx="380.0" cy="252.0" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--text-dim,#59636e);stroke-width:1.5"/><text x="380.0" y="256.0" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">55</text><circle cx="380.0" cy="220.0" r="12" style="fill:var(--accent,#2f7d4f);fill-opacity:0.18;stroke:var(--accent,#2f7d4f);stroke-width:1.5"/><text x="380.0" y="224.0" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">97</text><circle cx="335.0" cy="203.6" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--accent,#2f7d4f);stroke-width:1.5"/><text x="335.0" y="207.6" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">17</text><circle cx="311.1" cy="162.2" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--accent,#2f7d4f);stroke-width:1.5"/><text x="311.1" y="166.2" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">88</text><circle cx="319.4" cy="115.0" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--accent,#2f7d4f);stroke-width:1.5"/><text x="319.4" y="119.0" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">69</text><circle cx="356.1" cy="84.2" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--accent,#2f7d4f);stroke-width:1.5"/><text x="356.1" y="88.2" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">15</text><circle cx="403.9" cy="84.2" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--accent,#2f7d4f);stroke-width:1.5"/><text x="403.9" y="88.2" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">24</text><circle cx="440.6" cy="115.0" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--accent,#2f7d4f);stroke-width:1.5"/><text x="440.6" y="119.0" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">72</text><circle cx="448.9" cy="162.2" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--accent,#2f7d4f);stroke-width:1.5"/><text x="448.9" y="166.2" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">34</text><circle cx="425.0" cy="203.6" r="12" style="fill:none;fill-opacity:0.18;stroke:var(--accent,#2f7d4f);stroke-width:1.5"/><text x="425.0" y="207.6" font-size="11" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">46</text><text x="560.0" y="120.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">The sequence mod p repeats after</text><text x="560.0" y="138.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">about √p steps (birthday bound).</text><text x="560.0" y="166.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Working mod n, gcd(xᵢ − x₂ᵢ, n)</text><text x="560.0" y="184.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">reveals p when the cycle closes.</text></svg><figcaption>Figure 11.2. The tail and loop look like the Greek letter ρ, hence the name.</figcaption></figure>
<!-- /fig -->

```python
from attacks import pollard_rho, trial_division
from nt import random_prime
import time
n = random_prime(30) * random_prime(30)
t = time.perf_counter(); f = pollard_rho(n); t1 = time.perf_counter() - t
print(n, "=", f, "×", n // f, f"in {t1:.3f} s")
```

Three bad-parameter attacks break RSA instantly, whatever the key size:

| Mistake | Attack | Cost |
|---|---|---|
| $p$ and $q$ too close | Fermat: $n = a^2 - b^2$ | a few steps |
| $p - 1$ has only small factors | Pollard's $p - 1$ | fast |
| two keys share a prime | $\gcd(n_1, n_2)$ | one gcd |

The last one is not hypothetical: in 2012, researchers computed pairwise gcds of millions of public RSA keys and factored tens of thousands of them, mostly from devices with poor randomness at boot ([Chapter 21](21-randomness-and-side-channels.md)).

```python
from attacks import fermat, common_factor
from nt import random_prime, is_probable_prime

p = random_prime(512)
q = p + 2
while not is_probable_prime(q):
    q += 2                                  # q is the next prime after p: far too close
print(fermat(p * q) in (p, q))              # True, in one step

shared = random_prime(512)
n1, n2 = shared * random_prime(512), shared * random_prime(512)
print(common_factor(n1, n2) == shared)      # True
```

## Shor's algorithm

A large enough quantum computer would run **Shor's algorithm**, which solves both factoring and discrete logs, on curves too, in polynomial time. No such machine exists yet, but data recorded today could be decrypted later, so the move to post-quantum schemes has begun ([Chapter 23](23-post-quantum-cryptography.md)).

## Try it

Factor a number with Pollard's rho in your browser. Products of two 10-digit primes fall in well under a second; each extra 2 digits in the smaller prime costs about 10 times more.

<div id="calc-rho"></div>
