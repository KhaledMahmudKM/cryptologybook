# RSA

RSA, published by Rivest, Shamir and Adleman in 1977, was the first practical public-key system that does both encryption and signatures. Its security rests on factoring: multiplying two primes is easy, splitting the product is not.

## Keys

<!-- fig:rsa-keygen -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 230" role="img" aria-label="RSA key generation"><defs><marker id="p3-k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">RSA key generation with p = 61 and q = 53</text><rect x="24.0" y="80.0" width="136" height="60" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="92.0" y="108.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">pick primes</text><text x="92.0" y="124.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">p = 61, q = 53</text><path d="M160.0 110 H172.0" marker-end="url(#p3-k)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="172.0" y="80.0" width="136" height="60" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="240.0" y="108.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">n = p·q</text><text x="240.0" y="124.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">n = 3233</text><path d="M308.0 110 H320.0" marker-end="url(#p3-k)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="320.0" y="80.0" width="136" height="60" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="388.0" y="108.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">φ(n) = (p−1)(q−1)</text><text x="388.0" y="124.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">φ = 3120</text><path d="M456.0 110 H468.0" marker-end="url(#p3-k)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="468.0" y="80.0" width="136" height="60" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="536.0" y="108.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">pick e, gcd(e, φ) = 1</text><text x="536.0" y="124.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">e = 17</text><path d="M604.0 110 H616.0" marker-end="url(#p3-k)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="616.0" y="80.0" width="136" height="60" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="684.0" y="108.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">d = e⁻¹ mod φ</text><text x="684.0" y="124.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">d = 2753</text><rect x="172.0" y="168.0" width="420.0" height="0.0" rx="8" style="fill:none;stroke:none;stroke-width:1.25"/><text x="240.0" y="172.0" font-size="12" text-anchor="middle" style="fill:var(--accent,#2f7d4f);font-weight:600">public key (n, e) = (3233, 17)</text><text x="684.0" y="172.0" font-size="12" text-anchor="middle" style="fill:#d64545;font-weight:600">private key d = 2753</text><text x="24.0" y="210.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Security rests on p and q staying secret: anyone who factors n can compute φ and then d.</text></svg><figcaption>Figure 10.1. The textbook RSA example, step by step.</figcaption></figure>
<!-- /fig -->

1. Pick two large random primes $p$ and $q$, and set $n = pq$.
2. Compute $\varphi(n) = (p - 1)(q - 1)$, the number of values below $n$ coprime to it.
3. Pick a public exponent $e$ with $\gcd(e, \varphi(n)) = 1$. Almost everyone uses $e = 65537$.
4. Compute $d = e^{-1} \bmod \varphi(n)$ with extended Euclid ([Chapter 3](03-modular-arithmetic.md)).

The **public key** is $(n, e)$; the **private key** is $d$ (and $p$, $q$).

## Encrypt and decrypt

$$c = m^e \bmod n \qquad m = c^d \bmod n$$

<!-- fig:rsa-cycle -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 252" role="img" aria-label="RSA encryption and decryption"><defs><marker id="p3-c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Encrypt with e, decrypt with d: 65 → 2790 → 65</text><rect x="50.0" y="92.0" width="180" height="56" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="140.0" y="118.0" font-size="15" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">m = 65</text><text x="140.0" y="134.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">message as a number < n</text><rect x="530.0" y="92.0" width="180" height="56" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="620.0" y="118.0" font-size="15" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">c = 2790</text><text x="620.0" y="134.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">ciphertext</text><path d="M230 104 C 330 60, 430 60, 530 104" marker-end="url(#p3-c)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="380.0" y="64.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">c = m^e mod n = 65^17 mod 3233</text><path d="M530 136 C 430 180, 330 180, 230 136" marker-end="url(#p3-c)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="380.0" y="192.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">m = c^d mod n = 2790^2753 mod 3233</text><text x="24.0" y="232.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">It works because e·d ≡ 1 (mod φ(n)), so (m^e)^d = m^(1 + kφ) ≡ m by Euler's theorem.</text></svg><figcaption>Figure 10.2. Swap the roles of e and d and you have a signature.</figcaption></figure>
<!-- /fig -->

**Why it works.** $ed = 1 + k\varphi(n)$ for some $k$, and Euler's theorem says $m^{\varphi(n)} \equiv 1 \pmod{n}$ when $\gcd(m, n) = 1$. So $(m^e)^d = m \cdot (m^{\varphi(n)})^k \equiv m$.

**Worked example.** With the key above, encrypt $m = 65$: $c = 65^{17} \bmod 3233 = 2790$. Decrypt: $2790^{2753} \bmod 3233 = 65$.

```python
from nt import inverse
p, q, e = 61, 53, 17
n, phi = p * q, (p - 1) * (q - 1)
d = inverse(e, phi)
c = pow(65, e, n)
print(n, phi, d, c, pow(c, d, n))       # 3233 3120 2753 2790 65
```

## Signatures

Swap the exponents. To sign, hash the message and raise the hash to $d$; anyone can check with $e$:

$$s = H(m)^d \bmod n \qquad \text{valid if } s^e \equiv H(m) \pmod{n}$$

```python
from rsa import keygen, sign, verify
n, e, d, p, q = keygen(1024)
s = sign(b"I owe Bob 10 euros", n, d)
print(verify(b"I owe Bob 10 euros", s, n, e))   # True
print(verify(b"I owe Bob 99 euros", s, n, e))   # False
```

## Faster decryption with CRT

The private-key holder knows $p$ and $q$, so they can decrypt mod $p$ and mod $q$ separately, with exponents half the size, and combine the results with the Chinese remainder theorem. That is about four times faster, and every real implementation does it.

```python
from rsa import keygen, encrypt, decrypt, decrypt_crt
import time
n, e, d, p, q = keygen(2048)
c = encrypt(123456789, n, e)
t = time.perf_counter(); m1 = decrypt(c, n, d); t1 = time.perf_counter() - t
t = time.perf_counter(); m2 = decrypt_crt(c, p, q, d); t2 = time.perf_counter() - t
print(m1 == m2 == 123456789, f"plain {t1 * 1000:.1f} ms, CRT {t2 * 1000:.1f} ms")
```

## Textbook RSA is broken

Raw $m^e \bmod n$ has three fatal properties:

- **Deterministic.** The same message always gives the same ciphertext, so Eve can test guesses: "is it yes or no?"
- **Malleable.** $c_1 c_2 = (m_1 m_2)^e$, so anyone can turn an encryption of $m$ into an encryption of $2m$.
- **Small messages leak.** With $e = 3$ and $m^3 < n$, the "ciphertext" is just $m^3$: take an ordinary cube root.

```python
from rsa import keygen
from attacks import cube_root
n, e, d, p, q = keygen(1024, e=3)
m = int.from_bytes(b"top secret", "big")
c = pow(m, 3, n)                                   # m^3 is far smaller than n
print(cube_root(c).to_bytes(10, "big"))            # recovered without d

c2 = c * pow(2, 3, n) % n                          # malleability: now encrypts 2m
print(pow(c2, d, n) == 2 * m)
```

> **Always pad.** Real RSA encryption uses **OAEP**, which mixes random bytes into the message before exponentiating, and real signatures use **PSS**. The older PKCS#1 v1.5 encryption padding enabled Bleichenbacher's padding-oracle attack (1998), which still turns up in TLS servers. `rsa.py` includes an OAEP implementation to read.

```python
from rsa import keygen, oaep_encrypt, oaep_decrypt
n, e, d, p, q = keygen(1024)
c1, c2 = oaep_encrypt(b"yes", n, e), oaep_encrypt(b"yes", n, e)
print(c1 == c2)                       # False: randomized
print(oaep_decrypt(c1, n, d))         # b'yes'
```

## Key sizes

RSA keys must be much larger than elliptic-curve keys for the same security, because factoring has sub-exponential attacks ([Chapter 11](11-attacks-on-discrete-log-and-factoring.md)). 2048 bits is the minimum today and gives about 112-bit security; 3072 bits gives 128.

## Try it

Make a toy key from two primes and encrypt a number. The defaults are the textbook example; try primes of 20 digits or more.

<div id="calc-rsa"></div>
