# MACs and Authenticated Encryption

Encryption hides a message but doesn't stop anyone changing it. A **message authentication code** (MAC) detects changes, and **authenticated encryption** does both jobs at once.

## What a MAC does

A MAC takes a secret key and a message and returns a short **tag**. The receiver recomputes the tag with the same key; if it matches, the message is unchanged and came from someone holding the key. The security goal is **unforgeability**: without the key, nobody can produce a valid tag for any new message, even after seeing many valid pairs.

Unlike a signature, both sides hold the same key, so a MAC can't prove *which* of them wrote the message.

## HMAC

HMAC turns any hash into a MAC. The hash book covers it in detail ([HMAC chapter](https://khaledmahmudkm.github.io/cryptohashbook/#/07-hmac)):

$$\mathrm{HMAC}(k, m) = H\big((k \oplus \mathrm{opad}) \| H((k \oplus \mathrm{ipad}) \| m)\big)$$

> **Why not just hash(key ‖ message)?** With SHA-256 and other Merkle–Damgård hashes, anyone who sees $H(k \| m)$ can compute $H(k \| m \| \mathrm{pad} \| x)$ for an $x$ of their choice, without the key. This **length extension** let attackers forge Flickr API calls in 2009. HMAC's nested hash prevents it.

```python
import hmac, hashlib
key = b"Jefe"
msg = b"what do ya want for nothing?"
tag = hmac.new(key, msg, hashlib.sha256).hexdigest()
print(tag)   # RFC 4231 test case 2: 5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843

# verify in constant time: == leaks how many leading bytes matched
print(hmac.compare_digest(tag, hmac.new(key, msg, hashlib.sha256).hexdigest()))
```

## Combining a cipher and a MAC

There are three ways to combine them, and only one is safe in general:

- **Encrypt-then-MAC.** MAC the ciphertext. Safe: tampering is caught before decryption.
- **MAC-then-encrypt.** MAC the plaintext, then encrypt both. Used by old TLS, and the source of padding-oracle attacks.
- **Encrypt-and-MAC.** MAC the plaintext, send it beside the ciphertext. Used by SSH; the tag can leak information about the plaintext.

<!-- fig:etm -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 306" role="img" aria-label="Encrypt then MAC"><defs><marker id="p2-e" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Encrypt-then-MAC: check the tag before touching the ciphertext</text><rect x="25.0" y="90.0" width="130" height="40" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="90.0" y="114.3" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">plaintext</text><path d="M155 110 H213" marker-end="url(#p2-e)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="215.0" y="86.0" width="150" height="48" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="290.0" y="108.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">Encrypt</text><text x="290.0" y="124.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">key k₁</text><path d="M365 110 H423" marker-end="url(#p2-e)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="430.0" y="90.0" width="140" height="40" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="500.0" y="114.3" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">ciphertext</text><path d="M500 130 V172" marker-end="url(#p2-e)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="425.0" y="172.0" width="150" height="48" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="500.0" y="194.0" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">MAC</text><text x="500.0" y="210.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">key k₂</text><path d="M575 196 H633" marker-end="url(#p2-e)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><rect x="640.0" y="176.0" width="100" height="40" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="690.0" y="200.3" font-size="13" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">tag</text><text x="24.0" y="270.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Send ciphertext ‖ tag. The receiver recomputes the tag first and rejects any change, so a tampered</text><text x="24.0" y="288.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">ciphertext never reaches the decryption code. GCM and ChaCha20-Poly1305 build this in.</text></svg><figcaption>Figure 8.1. The safe way to combine a cipher and a MAC.</figcaption></figure>
<!-- /fig -->

```python
import hmac, hashlib, os
from modes import ctr

k_enc, k_mac = os.urandom(16), os.urandom(32)       # separate keys for each job

def seal(msg):
    nonce = os.urandom(12)
    ct = nonce + ctr(k_enc, nonce, msg)
    return ct + hmac.new(k_mac, ct, hashlib.sha256).digest()

def open_(box):
    ct, tag = box[:-32], box[-32:]
    if not hmac.compare_digest(tag, hmac.new(k_mac, ct, hashlib.sha256).digest()):
        raise ValueError("tampered")
    return ctr(k_enc, ct[:12], ct[12:])

box = seal(b"pay bob 10")
print(open_(box))
forged = bytearray(box); forged[12] ^= 0x01
try:
    open_(bytes(forged))
except ValueError as e:
    print("rejected:", e)
```

## AEAD: authenticated encryption with associated data

Modern protocols use one primitive that does both jobs: **AEAD**. It takes a key, a nonce, the plaintext and some **associated data** that stays readable but must not be changed (such as a header), and returns ciphertext plus tag. The two in TLS 1.3 are:

| AEAD | Cipher | MAC | Where it shines |
|---|---|---|---|
| AES-GCM | AES in CTR mode | GHASH over $\mathrm{GF}(2^{128})$ | CPUs with AES instructions |
| ChaCha20-Poly1305 | ChaCha20 | Poly1305 mod $2^{130} - 5$ | phones and CPUs without AES hardware |

**Poly1305** treats the message as the coefficients of a polynomial and evaluates it at a secret point $r$, modulo the prime $2^{130} - 5$. The full construction is about 20 lines in `chacha.py`.

```python
from chacha import aead_encrypt, aead_decrypt
key, nonce = bytes(range(32)), bytes(12)
box = aead_encrypt(key, nonce, b"meet at noon", aad=b"to: bob")
print(box.hex())
print(aead_decrypt(key, nonce, box, aad=b"to: bob"))
try:
    aead_decrypt(key, nonce, box, aad=b"to: eve")        # header changed
except ValueError as e:
    print("rejected:", e)
```

> **The nonce rule again.** Both AEADs fail badly on nonce reuse. With GCM, two messages under one nonce also reveal the GHASH key, letting an attacker forge tags. Use a counter, or a misuse-resistant mode such as AES-GCM-SIV when nonces can't be guaranteed unique.

## Try it

Seal a message with AES-GCM in your browser, then flip one hex digit of the ciphertext and try to open it.

<div id="calc-gcm"></div>
