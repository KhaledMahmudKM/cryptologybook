# Appendix: Python, Test Vectors and Exercises

Every listing in this book imports from a handful of small Python files in `code/`. They need Python 3.8 or later and nothing else, and the same files are loaded into the in-browser Python, which is why the chapters' cells can `import` them. Run any file directly (`python3 aes.py`) and it checks itself against the published test vectors.

## The code

| File | Chapters | What it holds |
|---|---|---|
| [`nt.py`](code/nt.py) | 3–4, 9–11 | `gcd`, `egcd`, `inverse`, `modpow`, `crt`, Miller–Rabin `is_probable_prime`, `random_prime`, `element_order` |
| [`classical.py`](code/classical.py) | 2 | Caesar and Vigenère, letter frequencies, chi-squared, index of coincidence, automatic breaking |
| [`chacha.py`](code/chacha.py) | 5, 8 | An LFSR, ChaCha20, Poly1305 and the ChaCha20-Poly1305 AEAD |
| [`aes.py`](code/aes.py) | 6 | AES-128/192/256 from GF(2⁸) up: S-box, round steps, key expansion, `encrypt_block` with an optional trace |
| [`modes.py`](code/modes.py) | 7–8 | PKCS#7 padding, ECB, CBC, CTR, and GCM with GHASH |
| [`rsa.py`](code/rsa.py) | 10 | Key generation, textbook RSA, CRT decryption, hash-then-sign, OAEP |
| [`attacks.py`](code/attacks.py) | 11 | Brute force, baby-step giant-step, Pohlig–Hellman, trial division, Pollard's rho and p − 1, Fermat, shared factors, cube roots |
| [`ec.py`](code/ec.py) | 12–17 | `Curve` with `add`, `mul`, `neg`, `points`, `order`; `add_real` for the geometry; ECDH and ECDSA; secp256k1 |
| [`exercises.py`](code/exercises.py) | 12–17 | Reference solutions for the elliptic-curve exercises below |
| [`kdf.py`](code/kdf.py) | 18, 20 | HMAC-SHA256, HKDF extract and expand, PBKDF2 |
| [`pki.py`](code/pki.py) | 19–20 | Toy certificates signed with ECDSA, chain validation, a demo root, intermediate and leaf |
| [`toytls.py`](code/toytls.py) | 20 | A TLS 1.3-shaped handshake: HKDF-Expand-Label, the key schedule, both sides of the message flow |
| [`mt.py`](code/mt.py) | 21 | Mersenne Twister untempering and cloning |
| [`zk.py`](code/zk.py) | 22, 24 | Schnorr's protocol, the simulator, Fiat–Shamir signatures |
| [`lwe.py`](code/lwe.py) | 23 | Regev's LWE encryption at toy size |
| [`shamir.py`](code/shamir.py) | 24 | Shamir split and combine, additive shares |

> **For learning only.** These files are written to be read, not deployed: they are not constant-time, they validate very little, and several use deliberately tiny parameters. Use a vetted library, such as `cryptography`, for anything real.

## Test vectors

**Symmetric primitives and key derivation** (all reproduced by the book's code):

| Source | Input | Expected |
|---|---|---|
| FIPS 197, Appendix C.1 | AES-128, key `000102…0f`, block `00112233…ff` | `69c4e0d86a7b0430d8cdb78070b4c55a` |
| FIPS 197, Appendix C.3 | AES-256, key `000102…1f`, same block | `8ea2b7ca516745bfeafc49904b496089` |
| RFC 8439, 2.4.2 | ChaCha20, key `000102…1f`, nonce `000000000000004a00000000`, counter 1, "Ladies and Gentlemen…" | starts `6e2e359a2568f98041ba0728dd0d6981` |
| NIST GCM test case 2 | AES-128-GCM, all-zero key, nonce and 16-byte block | ciphertext `0388dace60b6a392f328c2b971b2fe78`, tag `ab6e47d42cec13bdf53a67b21257bddf` |
| RFC 5869, test case 1 | HKDF-SHA256 | PRK `077709362c2e32df…c2b3e5`, OKM starts `3cb25f25faacd57a` |
| PBKDF2-HMAC-SHA256 | `password`, `salt`, 1 iteration | starts `120fb6cffcf8b32c43e7225256c4f837` |
| RFC 8448 | TLS 1.3 Early Secret with no PSK | `33ad0a1c607ec03b09e6cd9893680ce210adf300aa1f2660e1b22e10f170f92a` |

**Small public-key examples** worked by hand in the chapters:

| Input | Expected | Chapter |
|---|---|---|
| Diffie–Hellman, $p = 23$, $g = 5$, $a = 6$, $b = 15$ | shared secret $2$ | [Diffie–Hellman](09-diffie-hellman.md) |
| RSA, $p = 61$, $q = 53$, $e = 17$, $m = 65$ | $d = 2753$, $c = 2790$ | [RSA](10-rsa.md) |
| Schnorr, $p = 23$, $g = 4$, $x = 3$, $r = 5$, $c = 7$ | $t = 12$, $s = 4$ | [Zero knowledge](22-zero-knowledge-proofs.md) |
| Shamir over 97, shares $(1, 58)$, $(3, 23)$, $(4, 69)$ | secret $42$ | [Threshold](24-threshold-and-multi-party.md) |


**Toy curve** $y^2 = x^3 + 2x + 2 \bmod 17$, $G = (5, 1)$, $n = 19$:

| Input | Expected | Chapter |
|---|---|---|
| $(5, 1) + (6, 3)$ | $(10, 6)$ | [Finite fields](13-curves-over-finite-fields.md) |
| $2G$ | $(6, 3)$ | [Finite fields](13-curves-over-finite-fields.md) |
| $13G$ | $(16, 4)$ | [Scalar multiplication](14-scalar-multiplication.md) |
| ECDH, $a = 3$, $b = 7$ | shared $(6, 3)$ | [ECDH](15-ecdh.md) |
| ECDSA, $d = 7$, $z = 10$, $k = 3$ | $(r, s) = (10, 14)$ | [ECDSA](16-ecdsa.md) |

**secp256k1** public keys $Q = dG$ (hex), checked in the [real-world curves](17-real-world-curves.md) calculator:

| $d$ | x | y |
|---|---|---|
| 1 | `79be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798` | `483ada7726a3c4655da4fbfc0e1108a8fd17b448a68554199c47d08ffb10d4b8` |
| 2 | `c6047f9441ed7d6d3045406e95c07cd85c778e4b8cef3ca7abac09b95c709ee5` | `1ae168fea63dc339a3c58419466ceaeef7f632653266d0e1236431a950cfe52a` |
| 3 | `f9308a019258c31049344f85f89d5229b531c845836f99b08601f113bce036f9` | `388f7b0f632de8140fe337e62a37f3566500a99934c2231b6cb9fd7584b8e672` |

The $d = 1$ row is the generator $G$ from the SEC 2 standard.

## Exercises

### Elliptic curves

1. **Count points.** List the points of $y^2 = x^3 + x + 1 \bmod 23$ by hand for $x = 0 \dots 5$, then with `Curve(1, 1, 23).points()`. Does the total respect Hasse's bound? (28 points, $O$ included.)
2. **Associativity by brute force.** Check $(P + Q) + R = P + (Q + R)$ for all $19^3 = 6859$ triples on the toy curve.
3. **Not every point is a generator.** The curve in exercise 1 has 28 points, which is not prime. Find the order of every point. Which orders occur, and why must each divide 28?
4. **Baby-step giant-step.** Implement the $\sqrt{n}$ attack and find $k$ with $kG = (16, 4)$. Then time it on curves with $p$ near $10^4$, $10^6$ and $10^8$.
5. **Nonce reuse.** Sign $z_1 = 10$ and $z_2 = 4$ with $d = 7$ and the same $k = 3$. Recover $k$, then $d$, from the two signatures alone.
6. **A ladder.** Implement the Montgomery ladder, which does one addition and one doubling per bit whatever its value, and check it against `mul` for every $k$ from 0 to 18.

### Other parts

7. **Break a Vigenère cipher.** Encrypt a page of English with a 7-letter key, then recover the key with `classical.break_vigenere`. How short can the text get before it fails?
8. **Watch the avalanche.** With `aes.encrypt_block(..., trace=...)`, flip one plaintext bit and count how many state bits differ after each round.
9. **Padding oracle.** Write a function that decrypts CBC and only reports whether the padding was valid. Use it to recover a full plaintext block without the key.
10. **Pohlig–Hellman.** Find a prime $p$ where $p - 1$ has only small factors, and solve a discrete log modulo $p$ with `attacks.pohlig_hellman`. Then explain why safe primes stop it.
11. **Time your password store.** Pick an iteration count for `kdf.pbkdf2_sha256` that takes 100 ms on your machine. How many guesses a second does that allow an attacker with the same machine?
12. **Break TLS on purpose.** Change one byte of the ClientHello after the server has hashed it in `toytls.handshake`. Which check fails, and why?
13. **Shared primes at scale.** Generate 200 RSA moduli where a few share a prime, and find them all with pairwise `gcd`. (Real studies use a product tree to handle millions.)
14. **Fake proofs.** Show that a cheating prover who guesses the challenge in advance passes Schnorr's protocol, and estimate the probability with $q = 11$.
15. **Noise budget.** In `lwe.py`, increase the noise or the number of equations until decryption starts to fail. Compare with the calculator in [Chapter 23](23-post-quantum-cryptography.md).
16. **Proactive refresh.** Add shares of zero to an existing Shamir sharing so every share changes but the secret does not. Why does this make old stolen shares useless?

