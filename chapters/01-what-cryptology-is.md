# What Cryptology Is

Cryptology is the study of communicating safely when someone else is listening. It has two halves: **cryptography** builds the schemes, and **cryptanalysis** tries to break them.

## Four goals

Almost every scheme in this book serves one or more of four goals:

- **Confidentiality.** Only the intended reader can understand the message. Tools: ciphers ([Part II](05-one-time-pad-and-stream-ciphers.md)).
- **Integrity.** Any change to the message is detected. Tools: MACs and hashes ([Chapter 8](08-macs-and-authenticated-encryption.md)).
- **Authentication.** You know who sent it. Tools: MACs, signatures ([Chapter 16](16-ecdsa.md)).
- **Non-repudiation.** The sender can't later deny sending it. Tools: digital signatures, never MACs, because both sides know a MAC key.

## The cast

Cryptographers tell their stories with the same characters. Alice and Bob want to talk; **Eve** eavesdrops; **Mallory** sits in the middle and can change, drop, replay or inject messages.

<!-- fig:actors -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 336" role="img" aria-label="Alice, Bob, Eve and Mallory"><defs><marker id="p1-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--text-dim,#59636e)"/></marker></defs><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Eve can only listen; Mallory can change what Bob receives</text><rect x="35.0" y="102.0" width="150" height="56" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="110.0" y="128.0" font-size="15" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">Alice</text><text x="110.0" y="144.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">sender</text><rect x="575.0" y="102.0" width="150" height="56" rx="8" style="fill:var(--accent,#2f7d4f);fill-opacity:0.12;stroke:var(--accent,#2f7d4f);stroke-width:2"/><text x="650.0" y="128.0" font-size="15" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">Bob</text><text x="650.0" y="144.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">receiver</text><line x1="185.0" y1="130.0" x2="575.0" y2="130.0" marker-end="url(#p1-arrow)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="380.0" y="120.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">ciphertext over an open channel</text><rect x="175.0" y="222.0" width="170" height="56" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="260.0" y="248.0" font-size="15" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">Eve</text><text x="260.0" y="264.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">passive: reads</text><rect x="415.0" y="222.0" width="170" height="56" rx="8" style="fill:none;stroke:var(--text-dim,#59636e);stroke-width:1.25"/><text x="500.0" y="248.0" font-size="15" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:400">Mallory</text><text x="500.0" y="264.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">active: alters, injects</text><line x1="260.0" y1="222.0" x2="260.0" y2="136.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none;stroke-dasharray:4 4"/><path d="M500 222 V150" marker-end="url(#p1-arrow)" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none;stroke-dasharray:4 4"/><text x="270.0" y="185.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">copies</text><text x="510.0" y="185.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">replays, modifies</text><text x="24.0" y="316.0" font-size="13" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:400">Confidentiality defeats Eve. Integrity and authentication defeat Mallory.</text></svg><figcaption>Figure 1.1. The cast. Encryption alone stops Eve, not Mallory.</figcaption></figure>
<!-- /fig -->

## Kerckhoffs's principle

> **The enemy knows the system.** Auguste Kerckhoffs wrote in 1883 that a cipher must stay secure even if everything about it except the key falls into enemy hands. Claude Shannon later put it as "the enemy knows the system". Every modern standard, from AES to TLS, is published in full: the key is the only secret.

The reason is practical. A design is hard to keep secret and impossible to change once it leaks, while a key is small, random and cheap to replace. Publishing the design also lets thousands of experts look for flaws before attackers do.

## What can the attacker do?

We judge a cipher by the strongest attacker it resists. From weakest to strongest:

| Attack model | The attacker has | Real-world example |
|---|---|---|
| Ciphertext-only | intercepted ciphertexts | radio interception |
| Known-plaintext | some plaintext–ciphertext pairs | a letter that always starts "Dear Sir" |
| Chosen-plaintext | an encryption oracle: any plaintext, encrypted | a server that encrypts what you send it |
| Chosen-ciphertext | a decryption oracle too, for other ciphertexts | a server that reports padding errors |

Modern ciphers aim to resist the strongest of these. Classical ciphers ([Chapter 2](02-classical-ciphers.md)) fall to the weakest.

## Key size and brute force

Any cipher can be attacked by trying every key. A $k$-bit key has $2^k$ possibilities, so each extra bit doubles the work. Security levels are quoted in bits for this reason: "128-bit security" means the best attack costs about $2^{128}$ operations.

<!-- fig:brute-force -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360" role="img" aria-label="Brute-force time by key size"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Each extra key bit doubles the work</text><text x="24.0" y="50.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Time to try every key at a trillion (10¹²) guesses per second, log scale</text><line x1="165.0" y1="70.0" x2="165.0" y2="320.0" style="stroke:var(--border,#d0d7de);stroke-width:1.25;fill:none;stroke-dasharray:4 4"/><text x="165.0" y="66.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">1 s</text><line x1="221.2" y1="70.0" x2="221.2" y2="320.0" style="stroke:var(--border,#d0d7de);stroke-width:1.25;fill:none;stroke-dasharray:4 4"/><text x="221.2" y="66.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">1 year</text><line x1="297.3" y1="70.0" x2="297.3" y2="320.0" style="stroke:var(--border,#d0d7de);stroke-width:1.25;fill:none;stroke-dasharray:4 4"/><text x="297.3" y="66.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">age of universe</text><text x="138.0" y="104.0" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:400">40-bit key</text><rect x="150.0" y="90.0" width="15.3" height="20.0" rx="3" style="fill:var(--text-dim,#59636e);stroke:none;stroke-width:1.25;fill-opacity:0.35"/><text x="173.3" y="104.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">1 s  (1990s export crypto)</text><text x="138.0" y="144.0" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:400">56-bit key</text><rect x="150.0" y="130.0" width="51.4" height="20.0" rx="3" style="fill:var(--text-dim,#59636e);stroke:none;stroke-width:1.25;fill-opacity:0.35"/><text x="209.4" y="144.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">72,058 s  (DES)</text><text x="138.0" y="184.0" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:400">64-bit key</text><rect x="150.0" y="170.0" width="69.5" height="20.0" rx="3" style="fill:var(--text-dim,#59636e);stroke:none;stroke-width:1.25;fill-opacity:0.35"/><text x="227.5" y="184.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">10^7 s</text><text x="138.0" y="224.0" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:400">80-bit key</text><rect x="150.0" y="210.0" width="105.6" height="20.0" rx="3" style="fill:var(--text-dim,#59636e);stroke:none;stroke-width:1.25;fill-opacity:0.35"/><text x="263.6" y="224.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">10^12 s</text><text x="138.0" y="264.0" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:400">128-bit key</text><rect x="150.0" y="250.0" width="214.0" height="20.0" rx="3" style="fill:var(--accent,#2f7d4f);stroke:none;stroke-width:1.25;fill-opacity:0.6"/><text x="372.0" y="264.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">10^27 s  (AES-128)</text><text x="138.0" y="304.0" font-size="13" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:400">256-bit key</text><rect x="150.0" y="290.0" width="503.0" height="20.0" rx="3" style="fill:var(--accent,#2f7d4f);stroke:none;stroke-width:1.25;fill-opacity:0.6"/><text x="661.0" y="304.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">10^65 s  (AES-256)</text></svg><figcaption>Figure 1.2. Brute force on a log scale. 128-bit keys are out of reach of any conceivable computer.</figcaption></figure>
<!-- /fig -->

**Worked example.** At $10^{12}$ guesses per second, a 56-bit DES key falls in $2^{56}/10^{12} \approx 72{,}000$ seconds, about 20 hours. A 128-bit key takes $2^{128}/10^{12} \approx 3.4 \times 10^{26}$ seconds, about $10^{19}$ years.

```python
for bits in (40, 56, 64, 80, 128):
    seconds = 2**bits / 1e12          # a trillion guesses per second
    print(f"{bits:3d}-bit key: {seconds:10.3g} s = {seconds / 3.156e7:10.3g} years")
```

## A first cipher

XOR with a key is the building block of many ciphers. Encrypting and decrypting are the same operation, because $(m \oplus k) \oplus k = m$. Try changing the key or the message.

```python
message = b"MEET AT NOON"
key     = b"\x13\x37\xc0\xde" * 3          # 12 key bytes
cipher  = bytes(m ^ k for m, k in zip(message, key))
print(cipher.hex())
print(bytes(c ^ k for c, k in zip(cipher, key)))   # back to the message
```

The repeated 4-byte key is the weak spot here: [Chapter 5](05-one-time-pad-and-stream-ciphers.md) shows why a key must never repeat.

## Try it

How long would brute force take? Enter a key size and a guessing speed.

<div id="calc-bf"></div>
