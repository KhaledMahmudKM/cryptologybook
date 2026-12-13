# Threshold and Multi-Party Cryptography

A single private key is a single point of failure: one stolen laptop, one rogue administrator. Threshold cryptography splits a secret so that any $t$ of $n$ parties can use it but fewer learn nothing. Multi-party computation goes further and computes on secrets that nobody ever sees whole.

## Shamir secret sharing

Shamir (1979) hides the secret as the constant term of a random polynomial of degree $t - 1$ over a prime field, and hands party $i$ the point $(i, f(i))$.

$$f(x) = \text{secret} + a_1 x + a_2 x^2 + \cdots + a_{t-1} x^{t-1} \pmod p$$

<!-- fig:shamir -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 370" role="img" aria-label="Shamir secret sharing as a parabola"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Three points fix a parabola, and the secret is where it crosses x = 0</text><text x="24.0" y="50.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Shamir 3-of-5 sharing, drawn over the reals for clarity (real shares live mod a prime)</text><line x1="70.0" y1="330.0" x2="686.0" y2="330.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="70.0" y1="352.0" x2="70.0" y2="88.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M70.0,198.0 L75.5,194.7 L81.0,191.5 L86.5,188.4 L92.0,185.3 L97.5,182.3 L103.0,179.4 L108.5,176.5 L114.0,173.7 L119.5,171.0 L125.0,168.3 L130.5,165.7 L136.0,163.2 L141.5,160.7 L147.0,158.3 L152.5,155.9 L158.0,153.6 L163.5,151.4 L169.0,149.3 L174.5,147.2 L180.0,145.2 L185.5,143.3 L191.0,141.4 L196.5,139.6 L202.0,137.8 L207.5,136.1 L213.0,134.5 L218.5,133.0 L224.0,131.5 L229.5,130.1 L235.0,128.7 L240.5,127.4 L246.0,126.2 L251.5,125.0 L257.0,123.9 L262.5,122.9 L268.0,122.0 L273.5,121.1 L279.0,120.3 L284.5,119.5 L290.0,118.8 L295.5,118.2 L301.0,117.6 L306.5,117.1 L312.0,116.7 L317.5,116.3 L323.0,116.0 L328.5,115.8 L334.0,115.6 L339.5,115.5 L345.0,115.5 L350.5,115.5 L356.0,115.6 L361.5,115.8 L367.0,116.0 L372.5,116.3 L378.0,116.7 L383.5,117.1 L389.0,117.6 L394.5,118.2 L400.0,118.8 L405.5,119.5 L411.0,120.3 L416.5,121.1 L422.0,122.0 L427.5,122.9 L433.0,123.9 L438.5,125.0 L444.0,126.2 L449.5,127.4 L455.0,128.7 L460.5,130.1 L466.0,131.5 L471.5,133.0 L477.0,134.5 L482.5,136.1 L488.0,137.8 L493.5,139.6 L499.0,141.4 L504.5,143.3 L510.0,145.2 L515.5,147.2 L521.0,149.3 L526.5,151.4 L532.0,153.6 L537.5,155.9 L543.0,158.3 L548.5,160.7 L554.0,163.2 L559.5,165.7 L565.0,168.3 L570.5,171.0 L576.0,173.7 L581.5,176.5 L587.0,179.4 L592.5,182.3 L598.0,185.3 L603.5,188.4 L609.0,191.5 L614.5,194.7 L620.0,198.0 L625.5,201.3 L631.0,204.7 L636.5,208.2 L642.0,211.7 L647.5,215.3 L653.0,219.0 L658.5,222.7 L664.0,226.5 L669.5,230.4 L675.0,234.3 L680.5,238.3 L686.0,242.4" style="stroke:var(--accent,#2f7d4f);stroke-width:2;fill:none"/><circle cx="180.0" cy="145.2" r="7" style="fill:var(--accent,#2f7d4f);stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="180.0" y="131.2" font-size="11.5" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">share 1</text><text x="180.0" y="348.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">1</text><circle cx="290.0" cy="118.8" r="7" style="fill:none;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="290.0" y="104.8" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">share 2</text><text x="290.0" y="348.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">2</text><circle cx="400.0" cy="118.8" r="7" style="fill:var(--accent,#2f7d4f);stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="400.0" y="104.8" font-size="11.5" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">share 3</text><text x="400.0" y="348.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">3</text><circle cx="510.0" cy="145.2" r="7" style="fill:var(--accent,#2f7d4f);stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="510.0" y="131.2" font-size="11.5" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">share 4</text><text x="510.0" y="348.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">4</text><circle cx="620.0" cy="198.0" r="7" style="fill:none;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="620.0" y="184.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">share 5</text><text x="620.0" y="348.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">5</text><circle cx="70.0" cy="198.0" r="8" style="fill:#d64545;stroke:#d64545"/><text x="84.0" y="202.0" font-size="13" text-anchor="start" style="fill:#d64545;font-weight:600">secret = f(0)</text><text x="150.0" y="262.0" font-size="12" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:400">Any 3 shares → the parabola → the secret.</text><text x="150.0" y="282.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">2 shares fit every possible secret equally well.</text></svg><figcaption>Figure 24.1. A degree t − 1 polynomial needs t points; t − 1 points reveal nothing.</figcaption></figure>
<!-- /fig -->

- **Any $t$ shares recover the secret.** $t$ points determine a unique polynomial of degree $t - 1$, and the secret is $f(0)$.
- **Fewer than $t$ shares reveal nothing.** For every possible secret, there is exactly one polynomial through the $t - 1$ known points and $(0, \text{secret})$. Each candidate is equally likely, so this is perfect secrecy, as with the one-time pad ([Chapter 5](05-one-time-pad-and-stream-ciphers.md)), not merely computational.

## Recovering: Lagrange interpolation

Given shares $(x_i, y_i)$ for $i$ in a set $S$, the value at 0 is a weighted sum of the $y_i$:

$$f(0) = \sum_{i \in S} y_i \lambda_i, \qquad \lambda_i = \prod_{j \in S, j \ne i} \frac{-x_j}{x_i - x_j} \pmod p$$

**Worked example.** A 3-of-5 sharing over $p = 97$ with $f(x) = 42 + 11x + 5x^2$. The shares are $(1, 58)$, $(2, 84)$, $(3, 23)$, $(4, 69)$, $(5, 28)$. Recover from shares 1, 3 and 4:

| Share | $\lambda_i$ | Value mod 97 | $y_i \lambda_i$ |
|---|---|---|---|
| $(1, 58)$ | $\frac{(-3)(-4)}{(1-3)(1-4)} = \frac{12}{6}$ | $2$ | $116$ |
| $(3, 23)$ | $\frac{(-1)(-4)}{(3-1)(3-4)} = \frac{4}{-2}$ | $-2 \equiv 95$ | $-46$ |
| $(4, 69)$ | $\frac{(-1)(-3)}{(4-1)(4-3)} = \frac{3}{3}$ | $1$ | $69$ |
| **Sum** | | | $139 \equiv 42$ ✓ |

```python
from shamir import combine
shares = [(1, 58), (2, 84), (3, 23), (4, 69), (5, 28)]
print(combine([shares[0], shares[2], shares[3]], 97))       # 42
print(combine(shares[1:4], 97), combine(shares[2:], 97))    # any 3 work: 42 42
print(combine(shares[:2], 97))                               # 2 shares: a meaningless number
```

With the module's default prime $2^{127} - 1$, a real secret such as an AES key fits in one sharing:

```python
import secrets
from shamir import split, combine
key = secrets.randbits(126)
shares = split(key, t=3, n=5)
for x, y in shares:
    print(x, hex(y)[:20] + "…")
print(combine(shares[:3]) == key, combine([shares[0], shares[4], shares[2]]) == key)
```

> **Sharing is not using.** Recombining the key on one machine to use it brings back the single point of failure, if only for a moment. The real goal is to compute with the shares directly.

## Computing on shares

Additive sharing is even simpler: split $v$ into $n$ random numbers that add up to $v$ mod $p$. All $n$ are needed, and any $n - 1$ look uniformly random. Both kinds of sharing are **linear**: if every party adds its shares of $a$ and $b$, the results are shares of $a + b$. Sums, averages and any linear function come for free.

<!-- fig:secure-sum -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 308" role="img" aria-label="Additive secret sharing for a secure sum"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Secure sum: three salaries added without anyone seeing another's</text><text x="24.0" y="50.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Each person splits their value into 3 random shares that add up to it (mod p), and sends one share to each</text><text x="270.0" y="82.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">held by Alice</text><text x="410.0" y="82.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">held by Bob</text><text x="550.0" y="82.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">held by Carol</text><text x="184.0" y="115.0" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:600">Alice: 70 =</text><rect x="210.0" y="96.0" width="120.0" height="28.0" rx="5" style="fill:var(--accent,#2f7d4f);stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="270.0" y="115.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">23</text><rect x="350.0" y="96.0" width="120.0" height="28.0" rx="5" style="fill:none;stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="410.0" y="115.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">-9</text><rect x="490.0" y="96.0" width="120.0" height="28.0" rx="5" style="fill:none;stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="550.0" y="115.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">56</text><text x="184.0" y="159.0" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:600">Bob: 50 =</text><rect x="210.0" y="140.0" width="120.0" height="28.0" rx="5" style="fill:none;stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="270.0" y="159.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">-31</text><rect x="350.0" y="140.0" width="120.0" height="28.0" rx="5" style="fill:var(--accent,#2f7d4f);stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="410.0" y="159.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">64</text><rect x="490.0" y="140.0" width="120.0" height="28.0" rx="5" style="fill:none;stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="550.0" y="159.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">17</text><text x="184.0" y="203.0" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:600">Carol: 60 =</text><rect x="210.0" y="184.0" width="120.0" height="28.0" rx="5" style="fill:none;stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="270.0" y="203.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">12</text><rect x="350.0" y="184.0" width="120.0" height="28.0" rx="5" style="fill:none;stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="410.0" y="203.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">30</text><rect x="490.0" y="184.0" width="120.0" height="28.0" rx="5" style="fill:var(--accent,#2f7d4f);stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="550.0" y="203.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">18</text><line x1="200.0" y1="224.0" x2="620.0" y2="224.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="184.0" y="247.0" font-size="12.5" text-anchor="end" style="fill:var(--text-dim,#59636e);font-weight:400">column sums:</text><text x="270.0" y="247.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">4</text><text x="410.0" y="247.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">85</text><text x="550.0" y="247.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">91</text><text x="640.0" y="247.0" font-size="14" text-anchor="start" style="fill:var(--accent,#2f7d4f);font-weight:600">→ total 180</text><text x="24.0" y="288.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Each person publishes only their column sum. Any single column is random noise; the total is exact.</text></svg><figcaption>Figure 24.2. Multi-party computation in its simplest form (numbers kept small here for reading).</figcaption></figure>
<!-- /fig -->

```python
from shamir import additive_shares, PRIME
salaries = {"Alice": 70_000, "Bob": 50_000, "Carol": 60_000}
# each person splits their salary into 3 shares and sends share j to person j
dealt = {name: additive_shares(v, 3) for name, v in salaries.items()}
column_sums = [sum(dealt[name][j] for name in salaries) % PRIME for j in range(3)]
print([hex(c)[:12] + "…" for c in column_sums])    # each published value looks random
print(sum(column_sums) % PRIME)                     # 180000: the total, and nothing else
```

Multiplication is harder, because the product of two degree-$(t-1)$ polynomials has degree $2(t-1)$. Protocols handle it with an extra round of communication, often using precomputed "Beaver triples" of shares of $a$, $b$ and $ab$. With addition and multiplication, any function can be computed: that is **secure multi-party computation (MPC)**, in use for private auctions, joint fraud detection and privacy-preserving statistics.

## Threshold signatures

Schnorr signatures ([Chapter 22](22-zero-knowledge-proofs.md)) are linear in the key, so they can be made by a group. Share the private key $x$ with Shamir mod $q$. To sign, each signer $i$ in a group of $t$:

1. picks a nonce $r_i$ and publishes $t_i = g^{r_i}$;
2. everyone forms $t = \prod t_i$ and the challenge $c = H(t, m)$;
3. signer $i$ returns $s_i = r_i + c \lambda_i x_i \bmod q$, with its Lagrange weight $\lambda_i$.

Then $s = \sum s_i = r + cx$ with $r = \sum r_i$, an ordinary Schnorr signature. The full key $x$ never exists anywhere.

```python
import secrets
from zk import G, P, Q, keygen, verify, _hash
from shamir import split

x, y = keygen()                                  # in practice: distributed key generation, no dealer
shares = dict(split(x, t=2, n=3, p=Q))           # 2-of-3 shares of the signing key
signers = [1, 3]                                 # any two of the three
msg = b"move 5 BTC to cold storage"

def lagrange(i, group):
    num = den = 1
    for j in group:
        if j != i:
            num, den = num * -j % Q, den * (i - j) % Q
    return num * pow(den, -1, Q) % Q

r = {i: secrets.randbelow(Q) for i in signers}            # round 1: nonces
t = 1
for i in signers:
    t = t * pow(G, r[i], P) % P
c = _hash(t, msg)                                          # common challenge
s = sum(r[i] + c * lagrange(i, signers) * shares[i] for i in signers) % Q   # round 2
print(verify(y, msg, (c, s)))                              # True: an ordinary Schnorr signature
```

> **Do not ship this.** The naive two-round protocol above is vulnerable when many signing sessions run concurrently (the ROS attack, 2020). **FROST** (RFC 9591, 2024) fixes it with two nonces per signer bound to the message and the signing group. Threshold ECDSA is possible too but much more complex, since ECDSA's $k^{-1}$ is not linear; it is widely used in cryptocurrency custody.

## Where threshold schemes appear

| Use | What is split |
|---|---|
| Root keys of DNSSEC and certificate authorities | Key ceremonies with smart cards held by several officers |
| Cryptocurrency wallets and custody | Signing keys, with FROST or threshold ECDSA |
| Drand, the public randomness beacon | A BLS threshold signature over each round number |
| Password managers and backups | Recovery keys split among devices or trusted contacts |

## Try it

Shamir secret sharing with BigInt arithmetic in your browser. Split a secret, then paste any of the shares into the second calculator to recover it, or one share fewer to see a meaningless result.

<div id="calc-shamir"></div>

<div id="calc-combine"></div>
