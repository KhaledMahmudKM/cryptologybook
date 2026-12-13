# Key Derivation and Password Hashing

Keys should be uniformly random bytes, but what we usually have is either a human password or a raw Diffie–Hellman output. A key derivation function (KDF) turns either one into proper keys. The two cases need opposite designs: password hashing must be slow, and key expansion must be fast.

## Two jobs, two tools

| Input | Problem | Tool | Speed |
|---|---|---|---|
| A password like `hunter2` | Low entropy: attackers can guess it | PBKDF2, scrypt, Argon2id | Deliberately slow |
| A shared secret from ECDH | High entropy but not uniform, and you need several keys | HKDF | Fast |

## Storing passwords

A server must check passwords without keeping them. The obvious idea, storing `SHA-256(password)`, fails because SHA-256 is fast: a single GPU computes billions of hashes per second, and most real passwords appear in leaked wordlists.

```python
import hashlib
leaked = {                                   # a stolen table of unsalted SHA-256 hashes
    "alice": hashlib.sha256(b"sunshine").hexdigest(),
    "bob":   hashlib.sha256(b"hunter2").hexdigest(),
    "carol": hashlib.sha256(b"Xk#9q!vL2@w").hexdigest(),
}
wordlist = [b"123456", b"password", b"qwerty", b"sunshine", b"dragon", b"hunter2", b"letmein"]
table = {hashlib.sha256(w).hexdigest(): w for w in wordlist}      # build once, reuse forever
for user, h in leaked.items():
    print(user, table.get(h, "not in the wordlist"))
```

Alice and Bob fall instantly. The table was built once and works against every site that made the same mistake; large precomputed tables of this kind are called rainbow tables.

## Salt

<!-- fig:salt -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img" aria-label="Salted and unsalted password hashes"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Without salt, equal passwords give equal hashes; with salt, they don't</text><text x="24.0" y="70.0" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">no salt</text><text x="24.0" y="190.0" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">random salt per user</text><text x="40.0" y="96.0" font-size="12.5" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">alice</text><text x="120.0" y="96.0" font-size="12.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">"hunter2"</text><rect x="420.0" y="80.0" width="230.0" height="24.0" rx="5" style="fill:#d64545;stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="430.0" y="96.0" font-size="12.5" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">f52fbd32b2b3b86f…</text><text x="40.0" y="128.0" font-size="12.5" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">bob</text><text x="120.0" y="128.0" font-size="12.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">"hunter2"</text><rect x="420.0" y="112.0" width="230.0" height="24.0" rx="5" style="fill:#d64545;stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="430.0" y="128.0" font-size="12.5" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">f52fbd32b2b3b86f…</text><text x="40.0" y="216.0" font-size="12.5" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">alice</text><text x="120.0" y="216.0" font-size="12.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">"hunter2" + salt 9f2c</text><rect x="420.0" y="200.0" width="230.0" height="24.0" rx="5" style="fill:var(--accent,#2f7d4f);stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="430.0" y="216.0" font-size="12.5" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">0286b15bcf0ce137…</text><text x="40.0" y="248.0" font-size="12.5" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">bob</text><text x="120.0" y="248.0" font-size="12.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400;font-family:var(--mono,monospace)">"hunter2" + salt 41aa</text><rect x="420.0" y="232.0" width="230.0" height="24.0" rx="5" style="fill:var(--accent,#2f7d4f);stroke:var(--border,#d0d7de);stroke-width:1.25;fill-opacity:0.12"/><text x="430.0" y="248.0" font-size="12.5" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600;font-family:var(--mono,monospace)">dc420aa910795562…</text><text x="24.0" y="300.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">A salt makes precomputed tables useless and forces the attacker to crack each user separately.</text></svg><figcaption>Figure 18.1. Salts: one random value per password, stored next to the hash.</figcaption></figure>
<!-- /fig -->

A **salt** is a random value, 16 bytes is plenty, chosen per user and stored next to the hash. It is not secret. It does two things: equal passwords no longer give equal hashes, and a precomputed table is useless because the attacker would need one for every salt.

## Make each guess expensive: PBKDF2

A salt stops attacks on many users at once, but a single user's weak password can still be guessed. The remaining defence is to make every guess cost real work. **PBKDF2** (RFC 8018) iterates HMAC $c$ times:

<!-- fig:pbkdf2 -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 270" role="img" aria-label="PBKDF2 structure"><defs><marker id="p5-p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">PBKDF2 chains c HMACs and XORs them all together</text><text x="24.0" y="50.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">One output block: T = U₁ ⊕ U₂ ⊕ … ⊕ U<tspan baseline-shift="sub" font-size="75%">c</tspan>, with Uᵢ = HMAC(password, Uᵢ₋₁)</text><rect x="35.0" y="88.0" width="150" height="44" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="110.0" y="113.8" font-size="11.5" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">U₁ = HMAC(pw, salt‖1)</text><path d="M185 110 H195" marker-end="url(#p5-p)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="195.0" y="88.0" width="150" height="44" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="270.0" y="113.8" font-size="11.5" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">U₂ = HMAC(pw, U₁)</text><path d="M345 110 H355" marker-end="url(#p5-p)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="355.0" y="88.0" width="150" height="44" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="430.0" y="113.8" font-size="11.5" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">U₃ = HMAC(pw, U₂)</text><rect x="600.0" y="88.0" width="80" height="44" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="640.0" y="113.8" font-size="11.5" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">U<tspan baseline-shift="sub" font-size="75%">c</tspan></text><path d="M505 110 H560" marker-end="url(#p5-p)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none;stroke-dasharray:4 4"/><text x="548.0" y="100.0" font-size="11" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">… c − 3 more</text><path d="M110 132 V176" marker-end="url(#p5-p)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M270 132 V176" marker-end="url(#p5-p)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M430 132 V176" marker-end="url(#p5-p)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M640 132 V176" marker-end="url(#p5-p)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="60.0" y="180.0" width="640.0" height="36.0" rx="8" style="fill:var(--accent,#2f7d4f);stroke:var(--accent,#2f7d4f);stroke-width:1.25;fill-opacity:0.08"/><text x="380.0" y="203.0" font-size="12.5" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">XOR all of them: T = U₁ ⊕ U₂ ⊕ … ⊕ U<tspan baseline-shift="sub" font-size="75%">c</tspan>   (the derived key block)</text><text x="24.0" y="250.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">The defender pays c HMACs once per login; the attacker pays c HMACs for every guess.</text></svg><figcaption>Figure 18.2. Iterations turn a fast hash into a deliberately slow one.</figcaption></figure>
<!-- /fig -->

$$U_1 = \mathrm{HMAC}(P, S \| 1), \qquad U_i = \mathrm{HMAC}(P, U_{i-1}), \qquad T = U_1 \oplus U_2 \oplus \cdots \oplus U_c$$

**Worked example.** PBKDF2-HMAC-SHA256 with password `password` and salt `salt`:

| Iterations $c$ | First 16 bytes of the key | Cost per guess |
|---|---|---|
| 1 | `120fb6cffcf8b32c43e7225256c4f837` | 1 HMAC |
| 1,000 | `632c2812e46d4604102ba7618e9d6d7d` | 1,000 HMACs |
| 10,000 | `5ec02b91a4b59c6f59dd5fbe4ca649ec` | 10,000 HMACs |

Time grows linearly with $c$, for the attacker as much as for you. OWASP currently recommends 600,000 iterations for PBKDF2-HMAC-SHA256.

```python
from kdf import pbkdf2_sha256
import time
for c in (1, 1_000, 10_000):
    t = time.perf_counter()
    key = pbkdf2_sha256(b"password", b"salt", c)
    print(f"{c:>6} iterations: {key.hex()[:32]}  {1000 * (time.perf_counter() - t):.1f} ms")
```

A complete password store fits in a few lines. Note the constant-time comparison, explained in [Chapter 21](21-randomness-and-side-channels.md).

```python
import secrets, hmac
from kdf import pbkdf2_sha256
ITER = 20_000              # small so it runs quickly here; use 600,000 in real code

def store(password):
    salt = secrets.token_bytes(16)
    return f"pbkdf2_sha256${ITER}${salt.hex()}${pbkdf2_sha256(password.encode(), salt, ITER).hex()}"

def check(password, record):
    _, it, salt, want = record.split("$")
    got = pbkdf2_sha256(password.encode(), bytes.fromhex(salt), int(it))
    return hmac.compare_digest(got.hex(), want)

rec = store("correct horse battery staple")
print(rec[:60] + "…")
print(check("correct horse battery staple", rec), check("Tr0ub4dor&3", rec))
```

> **Prefer memory-hard functions.** PBKDF2 costs time only, and GPUs and ASICs run thousands of HMACs in parallel cheaply. **scrypt** and **Argon2id** (RFC 9106, winner of the 2015 Password Hashing Competition) also need a large block of memory per guess, which is what makes custom hardware expensive. OWASP's suggested minimum for Argon2id is 19 MiB of memory with 2 passes. Use PBKDF2 where a standard requires it.

## From one secret to many keys: HKDF

After ECDH both sides share a point's $x$-coordinate. It is secret, but not uniformly random, and a protocol needs several keys from it: one per direction, plus IVs. **HKDF** (RFC 5869) does this in two steps.

<!-- fig:hkdf -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 256" role="img" aria-label="HKDF extract and expand"><defs><marker id="p5-h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">HKDF: extract once, expand into as many keys as you need</text><rect x="20.0" y="78.0" width="160" height="44" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="100.0" y="104.3" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">shared secret (IKM)</text><rect x="20.0" y="138.0" width="160" height="44" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="100.0" y="164.3" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">salt</text><path d="M180 100 H220 V120 H250" marker-end="url(#p5-h)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M180 160 H220 V140 H250" marker-end="url(#p5-h)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="255.0" y="102.0" width="150" height="56" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="330.0" y="128.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">Extract</text><text x="330.0" y="144.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">PRK = HMAC(salt, IKM)</text><path d="M405 130 H445" marker-end="url(#p5-h)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="455.0" y="102.0" width="150" height="56" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="530.0" y="128.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">Expand</text><text x="530.0" y="144.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">HMAC(PRK, …‖info‖i)</text><path d="M605 116 H640 V80 H655" marker-end="url(#p5-h)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M605 130 H655" marker-end="url(#p5-h)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><path d="M605 144 H640 V180 H655" marker-end="url(#p5-h)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="662.0" y="84.0" font-size="12" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">"client key"</text><text x="662.0" y="134.0" font-size="12" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">"server key"</text><text x="662.0" y="184.0" font-size="12" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:400;font-family:var(--mono,monospace)">"client IV" …</text><text x="24.0" y="236.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Different info labels give independent keys, so one ECDH secret safely feeds a whole protocol (Chapter 20).</text></svg><figcaption>Figure 18.3. HKDF (RFC 5869).</figcaption></figure>
<!-- /fig -->

$$\mathrm{PRK} = \mathrm{HMAC}(\text{salt}, \text{IKM}), \qquad T_i = \mathrm{HMAC}(\mathrm{PRK}, T_{i-1} \| \text{info} \| i)$$

The output is $T_1 \| T_2 \| \cdots$, cut to the length you need. The `info` string names the purpose, so keys for different purposes are independent even though they come from the same secret.

**Worked example (RFC 5869, test case 1).** IKM is 22 bytes of `0b`, salt is `000102…0c`, info is `f0f1…f9`, length 42:

| Step | Value |
|---|---|
| PRK | `077709362c2e32df0ddc3f0dc47bba6390b6c73bb50f9c3122ec844ad7c2b3e5` |
| OKM | `3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865` |

```python
from kdf import hkdf_extract, hkdf_expand
prk = hkdf_extract(bytes(range(13)), bytes([0x0b] * 22))
print(prk.hex())
print(hkdf_expand(prk, bytes(range(0xf0, 0xfa)), 42).hex())
```

Now the real use: one ECDH secret, several keys.

```python
from ec import SECP256K1 as C, SECP256K1_G as G, SECP256K1_N as N, keygen, ecdh_shared
from kdf import hkdf
a, A = keygen(C, G, N)
b, B = keygen(C, G, N)
z = ecdh_shared(C, a, B)[0].to_bytes(32, "big")          # Alice's view; Bob gets the same
for label in (b"client key", b"server key", b"client iv"):
    print(label.decode().ljust(10), hkdf(z, b"", label, 16).hex())
```

> **Never use a password where a key belongs, or a raw ECDH output as a key.** Passwords go through a slow KDF; shared secrets go through HKDF. Both bind in a salt or context so that one mistake does not spread.

## Try it

PBKDF2 here runs in your browser's own Web Crypto. Raise the iterations and watch the time grow; the first line of the default output matches the table above.

<div id="calc-pbkdf2"></div>

HKDF, also through Web Crypto. The defaults are RFC 5869 test case 1; change the info label and the whole output changes.

<div id="calc-hkdf"></div>
