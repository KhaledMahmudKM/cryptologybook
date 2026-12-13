# Randomness and Side Channels

The algorithms in this book are sound; real systems mostly break around them. Two failures dominate: randomness that is not random enough, and implementations that leak secrets through time, power or faults.

## Where cryptography needs randomness

Keys, salts, IVs and nonces, ECDSA's per-signature $k$, the padding in OAEP, the ephemeral keys in TLS. Each one must be unpredictable to an attacker, and some, such as nonces, must also never repeat. A weak generator breaks all of them at once.

## random is not for secrets

Python's `random` module uses the Mersenne Twister (MT19937): excellent statistics, fast, reproducible from a seed, and completely predictable. Its state is 624 words of 32 bits, and each output is one state word passed through an invertible "tempering" step.

<!-- fig:mt-clone -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 286" role="img" aria-label="Cloning the Mersenne Twister"><defs><marker id="p5-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">random is predictable: 624 outputs reveal the whole generator</text><rect x="25.0" y="82.0" width="170" height="56" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="110.0" y="108.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">624 outputs</text><text x="110.0" y="124.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">e.g. leaked session IDs</text><path d="M195 110 H245" marker-end="url(#p5-m)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="255.0" y="82.0" width="150" height="56" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="330.0" y="108.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">untemper</text><text x="330.0" y="124.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">invert 4 shift-XORs</text><path d="M405 110 H455" marker-end="url(#p5-m)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="465.0" y="82.0" width="150" height="56" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="540.0" y="108.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">internal state</text><text x="540.0" y="124.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">624 × 32 bits</text><path d="M540 138 V180" marker-end="url(#p5-m)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="435.0" y="182.0" width="210" height="48" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="540.0" y="210.3" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">every future output</text><text x="24.0" y="266.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Use the secrets module (or os.urandom) for keys, tokens and nonces: it reads the OS's CSPRNG.</text></svg><figcaption>Figure 21.1. A statistical PRNG is not a cryptographic one.</figcaption></figure>
<!-- /fig -->

**Worked example: tempering is reversible.** One output of MT19937 is a state word `y` after four steps: `y ^= y >> 11`, then `y ^= (y << 7) & 0x9d2c5680`, then `y ^= (y << 15) & 0xefc60000`, then `y ^= y >> 18`. Each step XORs $y$ with a shifted copy of itself, and repeating the step a few times undoes it.

```python
from mt import untemper, MT19937
word = 0x12345678
out = MT19937([word] + [0] * 623, index=0).next32()     # temper one word
print(hex(out), hex(untemper(out)))                     # untempering gives the word back
```

Now the attack. Suppose a web app made its session tokens with `random.getrandbits(32)`, and an attacker collects 624 of them by signing up repeatedly:

```python
import random
from mt import clone
server = random.Random()                     # seeded from the OS: the seed itself is unguessable
seen = [server.getrandbits(32) for _ in range(624)]
twin = clone(seen)
predicted = [twin.next32() for _ in range(5)]
actual = [server.getrandbits(32) for _ in range(5)]
print(predicted)
print(actual)
print("every future token predicted:", predicted == actual)
```

> **Use the secrets module.** `secrets.token_bytes`, `secrets.token_hex` and `secrets.randbelow` read the operating system's cryptographically secure generator (CSPRNG), as does `os.urandom`. On Linux that is `getrandom()`, a ChaCha20-based generator seeded from hardware events. In the browser it is `crypto.getRandomValues`.

## Famous randomness failures

| Year | What happened | Cause |
|---|---|---|
| 2008 | Debian's OpenSSL could produce only 32,768 different keys | A code clean-up removed the entropy input, leaving the process ID as the only seed |
| 2010 | PlayStation 3 signing key extracted | ECDSA used the same $k$ for every signature ([Chapter 16](16-ecdsa.md)) |
| 2012 | About 0.5% of TLS hosts' RSA keys factored by a gcd | Devices generated primes right after boot, before they had entropy, and so shared primes ([Chapter 11](11-attacks-on-discrete-log-and-factoring.md)) |
| 2013 | Bitcoin stolen from Android wallets | A bug in Java's SecureRandom on Android repeated ECDSA nonces |

Repeated nonces are so dangerous that modern designs remove the need for randomness where they can: RFC 6979 and Ed25519 derive the signing nonce from the key and the message.

## Side channels: leaking through time

A **side channel** is information that leaks from how a computation runs rather than from its output: time, power use, electromagnetic radiation, sound, cache state.

The simplest timing leak is comparing a secret value, such as a MAC tag, byte by byte and returning at the first mismatch. A guess with a correct first byte takes slightly longer than a wrong one.

<!-- fig:timing -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 306" role="img" aria-label="Timing leak from early-exit comparison"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">An early-exit comparison takes longer the more leading characters match</text><text x="24.0" y="50.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Simulated cost of comparing each guess with the secret tag 8c1f, one unit per character checked</text><text x="150.0" y="91.0" font-size="12.5" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">guess "0000"</text><rect x="170.0" y="75.0" width="120.0" height="22.0" rx="3" style="fill:var(--text-dim,#59636e);stroke:none;stroke-width:1.25;fill-opacity:0.5"/><text x="298.0" y="91.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">1 step</text><text x="150.0" y="127.0" font-size="12.5" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">guess "8000"</text><rect x="170.0" y="111.0" width="240.0" height="22.0" rx="3" style="fill:var(--text-dim,#59636e);stroke:none;stroke-width:1.25;fill-opacity:0.5"/><text x="418.0" y="127.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">2 steps</text><text x="150.0" y="163.0" font-size="12.5" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">guess "8c00"</text><rect x="170.0" y="147.0" width="360.0" height="22.0" rx="3" style="fill:var(--text-dim,#59636e);stroke:none;stroke-width:1.25;fill-opacity:0.5"/><text x="538.0" y="163.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">3 steps</text><text x="150.0" y="199.0" font-size="12.5" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">guess "8c10"</text><rect x="170.0" y="183.0" width="480.0" height="22.0" rx="3" style="fill:var(--text-dim,#59636e);stroke:none;stroke-width:1.25;fill-opacity:0.5"/><text x="658.0" y="199.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">4 steps</text><text x="150.0" y="235.0" font-size="12.5" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">guess "8c1f"</text><rect x="170.0" y="219.0" width="480.0" height="22.0" rx="3" style="fill:var(--accent,#2f7d4f);stroke:none;stroke-width:1.25;fill-opacity:0.5"/><text x="658.0" y="235.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">4 steps, match</text><text x="24.0" y="286.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">The attacker learns the tag one character at a time: 16 + 16 + 16 + 16 tries instead of 16⁴.</text></svg><figcaption>Figure 21.2. Use a constant-time comparison such as hmac.compare_digest.</figcaption></figure>
<!-- /fig -->

Real timing differences are nanoseconds and need many repeated measurements; here we count comparison steps instead, which is exactly what those measurements estimate:

```python
import secrets
SECRET_TAG = secrets.token_hex(4)            # 8 hex characters the attacker wants

def leaky_equal(a, b):
    steps = 0
    for x, y in zip(a, b):
        steps += 1
        if x != y:
            return False, steps              # early exit: time depends on the secret
    return len(a) == len(b), steps

guess, tries = "", 0
for pos in range(8):
    # pick the character that kept the comparison going longest (ties: the one that matched)
    best = max("0123456789abcdef", key=lambda ch: leaky_equal((guess + ch).ljust(8, "-"), SECRET_TAG)[::-1])
    tries += 16
    guess += best
print(guess, guess == SECRET_TAG, f"{tries} tries instead of 16^8 = {16**8:,}")
```

> **Compare in constant time.** `hmac.compare_digest(a, b)` looks at every byte whatever the result. The same rule applies to all secret-dependent work: no branches on secret bits, no table lookups indexed by secret data. Table-based AES leaks its key through the CPU cache, which is why CPUs added AES instructions and why ChaCha20 uses only additions, rotations and XORs.

## Power and the exponent

Square-and-multiply ([Chapter 3](03-modular-arithmetic.md)) does an extra multiplication for every 1 bit of the exponent. On a smart card, an oscilloscope on the power line shows squares and multiplies as different shapes, and the private exponent can be read off a single trace. The defence is a regular algorithm such as the Montgomery ladder ([Chapter 14](14-scalar-multiplication.md)), which does the same operations for every bit, plus randomisation ("blinding") of the inputs.

```python
def ops(exponent):                           # the operation sequence an oscilloscope would show
    return "".join("SM" if bit == "1" else "S" for bit in bin(exponent)[3:])
d = 0b1011001
print(ops(d))                                # reading S/SM groups recovers the bits of d
```

## Fault attacks

If an attacker can make the hardware make a mistake, for example with a voltage glitch or a laser pulse, the wrong answer can leak the key. RSA with the CRT speed-up ([Chapter 10](10-rsa.md)) is the classic victim (Boneh, DeMillo and Lipton, 1997): if the half mod $q$ goes wrong but the half mod $p$ is right, then the faulty signature $s'$ satisfies $s'^e \equiv m \pmod p$ but not mod $q$, so

$$\gcd(s'^e - m, n) = p.$$

```python
from rsa import keygen
from nt import inverse, gcd
n, e, d, p, q = keygen(1024)
m = 0xC0FFEE
sp = pow(m, d % (p - 1), p)
sq = pow(m, d % (q - 1), q) ^ 1               # a single flipped bit in the mod-q half
s_bad = (sq + q * ((sp - sq) * inverse(q, p) % p)) % n     # recombine with CRT
print(gcd(pow(s_bad, e, n) - m, n) == p)     # one faulty signature factors n
```

> **Verify before you release.** Implementations check $s^e \equiv m$ before returning a signature, and randomised padding (PSS) hides $m$ from the attacker. Both defences are cheap; skipping them is not.

## Try it

The leaky comparison from the figure. Enter a secret and a guess to see how many characters the early-exit comparison checks before it gives up, and therefore what the attacker learns from the time.

<div id="calc-leak"></div>
