# Post-Quantum Cryptography

A large quantum computer would break every public-key system in Parts III and IV. Post-quantum cryptography replaces them with problems that, as far as anyone knows, quantum computers cannot solve either. The main replacement, ML-KEM (Kyber), rests on lattices and a deceptively simple idea: linear algebra with a little noise.

## What a quantum computer breaks

| Algorithm | Classical best attack | Quantum attack | Status |
|---|---|---|---|
| RSA, DH, ECDH, ECDSA, EdDSA | sub-exponential or $\sqrt{n}$ | **Shor's algorithm**, polynomial time | broken |
| AES, ChaCha20 | brute force, $2^k$ | Grover's search, about $2^{k/2}$ | use 256-bit keys |
| SHA-256, SHA-3 | birthday, $2^{128}$ for collisions | little practical speed-up | fine |

Shor's algorithm finds the period of $a^x \bmod n$, which gives both factoring and discrete logs, and it works on elliptic curves too. No machine today comes close to running it on real key sizes. The threat is already real, though: **harvest now, decrypt later**. Traffic recorded today can be decrypted once such a machine exists, so key exchange must move first.

## The new standards

In August 2024 NIST published its first post-quantum standards:

| Standard | Based on | Use | Public key | Ciphertext or signature |
|---|---|---|---|---|
| FIPS 203, **ML-KEM-768** (Kyber) | module lattices | key exchange | 1,184 bytes | 1,088 bytes |
| FIPS 204, **ML-DSA-65** (Dilithium) | module lattices | signatures | 1,952 bytes | 3,309 bytes |
| FIPS 205, **SLH-DSA-128s** (SPHINCS+) | hash functions only | signatures | 32 bytes | 7,856 bytes |
| for comparison: X25519 / Ed25519 | elliptic curves | both | 32 bytes | 32 / 64 bytes |

The price is size: tens of times larger keys and messages, though lattice operations themselves are fast. NIST also chose HQC, a code-based KEM, in 2025 as a backup to ML-KEM.

## Lattices

<!-- fig:lattice -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 436" role="img" aria-label="A lattice with a good and a bad basis"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">One lattice, two bases: short vectors make problems easy, long ones hide them</text><rect x="24.0" y="70.0" width="336.0" height="320.0" rx="6" style="fill:none;stroke:var(--border,#d0d7de);stroke-width:1.25"/><text x="192.0" y="90.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">good basis: short, nearly orthogonal</text><circle cx="36.0" cy="261.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="51.6" cy="209.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="67.2" cy="157.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="82.8" cy="105.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="56.8" cy="354.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="72.4" cy="302.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="88.0" cy="250.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="103.6" cy="198.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="119.2" cy="146.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="108.8" cy="344.4" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="124.4" cy="292.4" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="140.0" cy="240.4" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="155.6" cy="188.4" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="171.2" cy="136.4" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="160.8" cy="334.0" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="176.4" cy="282.0" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="192.0" cy="230.0" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="207.6" cy="178.0" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="223.2" cy="126.0" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="197.2" cy="375.6" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="212.8" cy="323.6" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="228.4" cy="271.6" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="244.0" cy="219.6" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="259.6" cy="167.6" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="275.2" cy="115.6" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="249.2" cy="365.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="264.8" cy="313.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="280.4" cy="261.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="296.0" cy="209.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="311.6" cy="157.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="327.2" cy="105.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="301.2" cy="354.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="316.8" cy="302.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="332.4" cy="250.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="348.0" cy="198.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><defs><marker id="p6-l0" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--accent,#2f7d4f)"/></marker></defs><line x1="192.0" y1="230.0" x2="244.0" y2="219.6" marker-end="url(#p6-l0)" style="stroke:var(--accent,#2f7d4f);stroke-width:2.2;fill:none"/><line x1="192.0" y1="230.0" x2="207.6" y2="178.0" marker-end="url(#p6-l0)" style="stroke:var(--accent,#2f7d4f);stroke-width:2.2;fill:none"/><rect x="400.0" y="70.0" width="336.0" height="320.0" rx="6" style="fill:none;stroke:var(--border,#d0d7de);stroke-width:1.25"/><text x="568.0" y="90.0" font-size="12" text-anchor="middle" style="fill:var(--text,#1f2328);font-weight:600">bad basis: same points, long skewed vectors</text><circle cx="412.0" cy="261.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="427.6" cy="209.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="443.2" cy="157.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="458.8" cy="105.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="432.8" cy="354.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="448.4" cy="302.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="464.0" cy="250.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="479.6" cy="198.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="495.2" cy="146.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="484.8" cy="344.4" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="500.4" cy="292.4" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="516.0" cy="240.4" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="531.6" cy="188.4" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="547.2" cy="136.4" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="536.8" cy="334.0" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="552.4" cy="282.0" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="568.0" cy="230.0" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="583.6" cy="178.0" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="599.2" cy="126.0" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="573.2" cy="375.6" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="588.8" cy="323.6" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="604.4" cy="271.6" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="620.0" cy="219.6" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="635.6" cy="167.6" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="651.2" cy="115.6" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="625.2" cy="365.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="640.8" cy="313.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="656.4" cy="261.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="672.0" cy="209.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="687.6" cy="157.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="703.2" cy="105.2" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="677.2" cy="354.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="692.8" cy="302.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="708.4" cy="250.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><circle cx="724.0" cy="198.8" r="2.6" style="fill:var(--text-dim,#59636e)"/><defs><marker id="p6-l1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--accent,#2f7d4f)"/></marker></defs><line x1="568.0" y1="230.0" x2="687.6" y2="157.2" marker-end="url(#p6-l1)" style="stroke:var(--accent,#2f7d4f);stroke-width:2.2;fill:none"/><line x1="568.0" y1="230.0" x2="635.6" y2="167.6" marker-end="url(#p6-l1)" style="stroke:var(--accent,#2f7d4f);stroke-width:2.2;fill:none"/><text x="24.0" y="416.0" font-size="12" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">Finding the shortest vector, or the lattice point closest to a target, is hard in high dimensions given only a bad basis.</text></svg><figcaption>Figure 23.1. Lattice cryptography: the private key is a good basis; the public key is a bad one.</figcaption></figure>
<!-- /fig -->

A **lattice** is every integer combination of some basis vectors: a regular grid of points, possibly skewed. The same lattice has many bases. With a short, nearly orthogonal basis it is easy to find the lattice point closest to any target; with a long, skewed basis of the same lattice, in hundreds of dimensions, nobody knows how to do it efficiently, classically or with a quantum computer.

## Learning with errors

LWE (Regev, 2005) is the form of this problem that cryptographers use. Choose a secret vector $s$ mod $q$. Without noise, a list of equations $b = A s \bmod q$ is solved by Gaussian elimination:

```python
import secrets
q, n = 3329, 4
s = [secrets.randbelow(q) for _ in range(n)]
A = [[secrets.randbelow(q) for _ in range(n)] for _ in range(n)]
b = [sum(a * x for a, x in zip(row, s)) % q for row in A]

def solve(A, b, q):                              # Gaussian elimination mod a prime
    M = [row[:] + [v] for row, v in zip(A, b)]
    for col in range(len(A)):
        piv = next(r for r in range(col, len(M)) if M[r][col])
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, q)
        M[col] = [v * inv % q for v in M[col]]
        for r in range(len(M)):
            if r != col and M[r][col]:
                f = M[r][col]
                M[r] = [(v - f * w) % q for v, w in zip(M[r], M[col])]
    return [row[-1] for row in M]

print(solve(A, b, q) == s)                                        # True: easy
noisy = [(v + secrets.choice([-2, -1, 1, 2])) % q for v in b]     # add a tiny error to each
print(solve(A, noisy, q) == s, solve(A, noisy, q)[:2], s[:2])     # False: wildly off
```

Errors of $\pm 2$ out of 3329 turn the answer into garbage, because elimination multiplies and adds them until they are as large as $q$. Recovering $s$ from many noisy equations is the **LWE problem**. Regev proved that solving it on average would solve hard lattice problems in the worst case.

## Encrypting a bit

`lwe.py` implements Regev's encryption at toy size ($q = 3329$, a secret of 16 small numbers, 40 noisy equations).

- **Key.** Secret $s$ small. Public key: random $A$ and $b = As + e$ with small noise $e$.
- **Encrypt a bit.** Add up a random subset of the equations to get $(u, v)$, and add $\lfloor q/2 \rfloor$ to $v$ if the bit is 1.
- **Decrypt.** Compute $v - \langle u, s \rangle$. This is the sum of a few small noise terms, plus $q/2$ for a 1. Round: near 0 means 0, near $q/2$ means 1.

<!-- fig:lwe-noise -->
<figure class="ecfig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 240" role="img" aria-label="LWE decryption noise"><text x="24.0" y="30.0" font-size="15" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:600">Decryption lands near 0 for a 0 bit and near q/2 for a 1 bit</text><text x="24.0" y="50.0" font-size="11.5" text-anchor="start" style="fill:var(--text-dim,#59636e);font-weight:400">v − ⟨u, s⟩ mod 3329 for 400 toy LWE ciphertexts; the noise is tiny compared with the gap</text><rect x="210.0" y="70.0" width="340.0" height="160.0" rx="0" style="fill:var(--accent,#2f7d4f);stroke:none;stroke-width:1.25;fill-opacity:0.06"/><text x="380.0" y="88.0" font-size="11.5" text-anchor="middle" style="fill:var(--accent,#2f7d4f);font-weight:600">decrypts to 1</text><text x="125.0" y="88.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:600">decrypts to 0</text><text x="635.0" y="88.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:600">decrypts to 0</text><line x1="40.0" y1="200.0" x2="720.0" y2="200.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><line x1="40.0" y1="200.0" x2="40.0" y2="206.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="40.0" y="222.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">0</text><line x1="209.9" y1="200.0" x2="209.9" y2="206.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="209.9" y="222.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">q/4</text><line x1="379.9" y1="200.0" x2="379.9" y2="206.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="379.9" y="222.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">q/2</text><line x1="549.8" y1="200.0" x2="549.8" y2="206.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="549.8" y="222.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">3q/4</text><line x1="720.0" y1="200.0" x2="720.0" y2="206.0" style="stroke:var(--text-dim,#59636e);stroke-width:1.25;fill:none"/><text x="720.0" y="222.0" font-size="11.5" text-anchor="middle" style="fill:var(--text-dim,#59636e);font-weight:400">q</text><rect x="718.2" y="140.6" width="3.0" height="59.4" rx="0" style="fill:var(--text,#1f2328);stroke:none;stroke-width:1.25;fill-opacity:0.8"/><rect x="379.9" y="170.0" width="3.0" height="30.0" rx="0" style="fill:var(--accent,#2f7d4f);stroke:none;stroke-width:1.25;fill-opacity:0.8"/><rect x="378.3" y="120.0" width="3.0" height="80.0" rx="0" style="fill:var(--accent,#2f7d4f);stroke:none;stroke-width:1.25;fill-opacity:0.8"/><rect x="719.8" y="183.9" width="3.0" height="16.1" rx="0" style="fill:var(--text,#1f2328);stroke:none;stroke-width:1.25;fill-opacity:0.8"/><rect x="40.0" y="165.6" width="3.0" height="34.4" rx="0" style="fill:var(--text,#1f2328);stroke:none;stroke-width:1.25;fill-opacity:0.8"/><rect x="381.5" y="199.4" width="3.0" height="0.6" rx="0" style="fill:var(--accent,#2f7d4f);stroke:none;stroke-width:1.25;fill-opacity:0.8"/><rect x="376.6" y="199.4" width="3.0" height="0.6" rx="0" style="fill:var(--accent,#2f7d4f);stroke:none;stroke-width:1.25;fill-opacity:0.8"/><rect x="716.5" y="198.9" width="3.0" height="1.1" rx="0" style="fill:var(--text,#1f2328);stroke:none;stroke-width:1.25;fill-opacity:0.8"/><text x="388.0" y="140.0" font-size="11" text-anchor="start" style="fill:var(--accent,#2f7d4f);font-weight:400">all 200 ones land here</text><text x="48.0" y="140.0" font-size="11" text-anchor="start" style="fill:var(--text,#1f2328);font-weight:400">zeros: just above 0 …</text><text x="712.0" y="140.0" font-size="11" text-anchor="end" style="fill:var(--text,#1f2328);font-weight:400">… or just below q</text></svg><figcaption>Figure 23.2. Too much noise would push values across the q/4 boundaries and cause errors; real schemes bound it.</figcaption></figure>
<!-- /fig -->

```python
from lwe import keygen, encrypt, decrypt, noise_of, Q
s, pub = keygen()
for bit in (0, 1, 1, 0):
    ct = encrypt(pub, bit)
    print(bit, "→ decrypts to", decrypt(s, ct), " noise", noise_of(s, ct, bit), " of a margin of", Q // 4)
```

Without $s$, the ciphertext looks like random numbers: telling an encryption of 0 from one of 1 means solving LWE.

> **From Regev to Kyber.** ML-KEM uses the same idea with three upgrades. Vectors of numbers become vectors of polynomials in $\mathbb{Z}_q[x]/(x^{256} + 1)$ ("module" LWE), which packs 256 bits into one ciphertext and makes keys far smaller. Multiplication uses the number-theoretic transform, an FFT mod $q$. And a transform by Fujisaki and Okamoto turns the encryption into a KEM that is safe even when attackers submit malformed ciphertexts.

## Hash-based signatures

Signatures can be built from a hash function alone, the most conservative assumption in cryptography. Lamport's one-time signature (1979) is the seed: the private key is 256 pairs of random values, the public key their hashes, and a signature reveals one value from each pair, chosen by the bits of the message hash.

```python
import hashlib, secrets
H = lambda b: hashlib.sha256(b).digest()
bits = lambda m: [(int.from_bytes(H(m), "big") >> i) & 1 for i in range(256)]

sk = [(secrets.token_bytes(32), secrets.token_bytes(32)) for _ in range(256)]
pk = [(H(a), H(b)) for a, b in sk]
sign = lambda m: [sk[i][bit] for i, bit in enumerate(bits(m))]
verify = lambda m, sig: all(H(v) == pk[i][bit] for i, (v, bit) in enumerate(zip(sig, bits(m))))

sig = sign(b"hello")
print(verify(b"hello", sig), verify(b"hellO", sig), f"signature: {32 * 256:,} bytes")
```

Each key may sign only **once**: a second signature reveals more of the private values and lets others forge. SLH-DSA builds a large tree of such one-time keys so one public key can sign many messages, at the cost of 8 to 50 KB signatures.

## Migrating

Today's practice is **hybrid**: combine a classical and a post-quantum algorithm so the result is safe if either holds. TLS's X25519MLKEM768 ([Chapter 20](20-tls-1-3.md)) is already the default in major browsers. Signatures are moving more slowly, because certificates chain several of them and their size adds up in every handshake.

## Try it

Toy LWE encryption with adjustable noise. Each run encrypts many random bits and counts decryption errors. Raise the noise bound or the number of equations added together and watch errors appear once the noise can cross $q/4$.

<div id="calc-lwe"></div>
