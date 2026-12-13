"""figs_part56.py — figures for Part V (protocols) and Part VI (beyond)."""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
from svgkit import INK, DIM, GRID, ACC, TINT, WARN, s, text, rect, line, path, marker, box, svg, figure, title  # noqa: E402


# ---------------------------------------------------------------- Part V ----
def fig_salt():
    import hashlib
    h = lambda b: hashlib.sha256(b).hexdigest()[:16] + "…"
    body = title("Without salt, equal passwords give equal hashes; with salt, they don't")
    rows = [("alice", "hunter2", None), ("bob", "hunter2", None), ("alice", "hunter2", "9f2c"), ("bob", "hunter2", "41aa")]
    body.append(text(24, 70, "no salt", 13, INK, 600))
    body.append(text(24, 190, "random salt per user", 13, INK, 600))
    for i, (u, pw, salt) in enumerate(rows):
        y = 96 + i * 32 + (56 if i >= 2 else 0)
        same = salt is None
        body.append(text(40, y, u, 12.5, INK, mono=True))
        body.append(text(120, y, f'"{pw}"' + (f' + salt {salt}' if salt else ""), 12.5, DIM, mono=True))
        hv = h(pw.encode()) if same else h(bytes.fromhex(salt) + pw.encode())
        body.append(rect(420, y - 16, 230, 24, rx=5, stroke=GRID, fill=WARN if same else ACC, opacity=0.12))
        body.append(text(430, y, hv, 12.5, INK, 600, mono=True))
    body.append(text(24, 300, "A salt makes precomputed tables useless and forces the attacker to crack each user separately.", 12, DIM))
    return figure(svg(760, 320, "Salted and unsalted password hashes", body),
                  "Figure 18.1. Salts: one random value per password, stored next to the hash.")


UC = 'U<tspan baseline-shift="sub" font-size="75%">c</tspan>'


def fig_pbkdf2():
    mk = "p5-p"
    body = [marker(mk)] + title("PBKDF2 chains c HMACs and XORs them all together",
                                f"One output block: T = U₁ ⊕ U₂ ⊕ … ⊕ {UC}, with Uᵢ = HMAC(password, Uᵢ₋₁)")
    xs = [110, 270, 430, 640]
    labs = ["U₁ = HMAC(pw, salt‖1)", "U₂ = HMAC(pw, U₁)", "U₃ = HMAC(pw, U₂)", UC]
    for i, (x, l) in enumerate(zip(xs, labs)):
        body.append(box(x, 110, 150 if i < 3 else 80, 44, l, i == 3, 11.5))
        if i < 2:
            body.append(path(f"M{x + 75} 110 H{xs[i + 1] - 75}", arrow=mk))
    body.append(path(f"M{xs[2] + 75} 110 H{xs[3] - 40 - 40}", arrow=mk, dash="4 4"))
    body.append(text(548, 100, "… c − 3 more", 11, DIM, anchor="middle"))
    for x in xs:
        body.append(path(f"M{x} 132 V176", arrow=mk))
    body.append(rect(60, 180, 640, 36, stroke=ACC, fill=ACC, opacity=0.08))
    body.append(text(380, 203, f"XOR all of them: T = U₁ ⊕ U₂ ⊕ … ⊕ {UC}   (the derived key block)", 12.5, INK, 600, "middle"))
    body.append(text(24, 250, "The defender pays c HMACs once per login; the attacker pays c HMACs for every guess.", 12, DIM))
    return figure(svg(760, 270, "PBKDF2 structure", body),
                  "Figure 18.2. Iterations turn a fast hash into a deliberately slow one.")


def fig_hkdf():
    mk = "p5-h"
    body = [marker(mk)] + title("HKDF: extract once, expand into as many keys as you need")
    body += [
        box(100, 100, 160, 44, "shared secret (IKM)"), box(100, 160, 160, 44, "salt"),
        path("M180 100 H220 V120 H250", arrow=mk), path("M180 160 H220 V140 H250", arrow=mk),
        box(330, 130, 150, 56, "Extract", True, 13, "PRK = HMAC(salt, IKM)"),
        path("M405 130 H445", arrow=mk),
        box(530, 130, 150, 56, "Expand", True, 13, "HMAC(PRK, …‖info‖i)"),
        path("M605 116 H640 V80 H655", arrow=mk), path("M605 130 H655", arrow=mk), path("M605 144 H640 V180 H655", arrow=mk),
        text(662, 84, '"client key"', 12, INK, mono=True), text(662, 134, '"server key"', 12, INK, mono=True),
        text(662, 184, '"client IV" …', 12, INK, mono=True),
        text(24, 236, "Different info labels give independent keys, so one ECDH secret safely feeds a whole protocol (Chapter 20).", 12, DIM),
    ]
    return figure(svg(760, 256, "HKDF extract and expand", body), "Figure 18.3. HKDF (RFC 5869).")


def fig_chain():
    mk = "p5-c"
    body = [marker(mk)] + title("A browser trusts a site because a chain of signatures ends in its trust store")
    items = [(130, "Root CA", "self-signed, in the trust store", True),
             (380, "Intermediate CA", "signed by the root", False),
             (630, "shop.example", "leaf: signed by the intermediate", False)]
    for x, a, b, main in items:
        body.append(box(x, 120, 210, 60, a, main, 14, b))
    body.append(path("M235 120 H275", arrow=mk))
    body.append(path("M485 120 H525", arrow=mk))
    body.append(text(255, 108, "signs", 11, DIM, anchor="middle"))
    body.append(text(505, 108, "signs", 11, DIM, anchor="middle"))
    body.append(rect(24, 175, 212, 36, fill=TINT, stroke="none"))
    body.append(text(130, 198, "trust store (about 150 roots)", 11.5, DIM, anchor="middle"))
    checks = ["name matches the site", "dates are valid", "each signature verifies with the issuer's key",
              "issuers are allowed to issue (CA flag)", "nothing is revoked", "it appears in Certificate Transparency logs"]
    body.append(text(24, 244, "The client checks:", 12.5, INK, 600))
    for i, c in enumerate(checks):
        body.append(text(40 + (i % 2) * 360, 268 + (i // 2) * 20, "• " + c, 12, DIM))
    return figure(svg(760, 330, "Certificate chain of trust", body),
                  "Figure 19.1. Root, intermediate, leaf. The root key stays offline; intermediates do the daily signing.")


def fig_tls_handshake():
    mk = "p5-t"
    cx, sx = 150, 610
    body = [marker(mk)] + title("TLS 1.3: one round trip, and everything after ServerHello is encrypted")
    body.append(box(cx, 70, 120, 36, "Client", True))
    body.append(box(sx, 70, 120, 36, "Server", True))
    body.append(line(cx, 88, cx, 500, stroke=GRID))
    body.append(line(sx, 88, sx, 500, stroke=GRID))
    msgs = [(120, "→", "ClientHello + key_share", "supported ciphers, client ECDH share", False),
            (180, "←", "ServerHello + key_share", "chosen cipher, server ECDH share", False),
            (250, "←", "{EncryptedExtensions}", "", True),
            (294, "←", "{Certificate}", "server's certificate chain", True),
            (338, "←", "{CertificateVerify}", "signature over the transcript so far", True),
            (382, "←", "{Finished}", "MAC over the transcript", True),
            (440, "→", "{Finished}", "", True),
            (482, "↔", "[application data]", "", True)]
    for y, d, lab, sub, encd in msgs:
        if d == "→":
            body.append(line(cx, y, sx, y, stroke=ACC if encd else DIM, arrow=mk, sw=1.5))
        elif d == "←":
            body.append(line(sx, y, cx, y, stroke=ACC if encd else DIM, arrow=mk, sw=1.5))
        else:
            body.append(line(cx, y, sx, y, stroke=ACC, sw=1.5, dash="6 3"))
        body.append(text(380, y - 6, lab, 12.5, INK, 600, "middle", mono=True))
        if sub:
            body.append(text(380, y + 13, sub, 10.5, DIM, anchor="middle"))
    body.append(rect(cx - 70, 206, 80, 22, fill=TINT, stroke="none", rx=4))
    body.append(text(cx - 30, 221, "keys!", 11, ACC, 600, "middle"))
    body.append(text(24, 530, "{…} = encrypted with handshake keys; […] = encrypted with application keys. Both sides can compute", 11.5, DIM))
    body.append(text(24, 546, "the handshake keys right after ServerHello, because each has the other's ECDH share.", 11.5, DIM))
    return figure(svg(760, 564, "TLS 1.3 handshake", body),
                  "Figure 20.1. The full TLS 1.3 handshake (RFC 8446).")


def fig_key_schedule():
    mk = "p5-k"
    body = [marker(mk)] + title("The TLS 1.3 key schedule: three HKDF-Extract steps, each feeding the next")
    stages = [(120, "Early Secret", "Extract(0, PSK or 0)"), (120 + 130, "Handshake Secret", "Extract(derived, ECDHE)"),
              (120 + 260, "Master Secret", "Extract(derived, 0)")]
    for y, a, b in stages:
        body.append(box(200, y - 30, 250, 52, a, True, 13, b))
    for y in (stages[0][0], stages[1][0]):
        body.append(path(f"M200 {y - 4} V{y + 74}", arrow=mk))
        body.append(text(210, y + 42, "Derive-Secret(., \"derived\", \"\")", 10.5, DIM, mono=True))
    outs = [(stages[1][0] - 30, ["client handshake traffic secret", "server handshake traffic secret"]),
            (stages[2][0] - 30, ["client application traffic secret", "server application traffic secret", "resumption secret"])]
    for y, labs in outs:
        for i, l in enumerate(labs):
            yy = y - 16 + i * 22
            body.append(path(f"M325 {y} H360 V{yy} H400", arrow=mk))
            body.append(text(408, yy + 4, l, 11.5, INK, mono=True))
    body.append(text(24, 440, "Each secret is bound to the transcript hash, then HKDF-Expand-Label turns it into a key and IV.", 12, DIM))
    return figure(svg(760, 460, "TLS 1.3 key schedule", body),
                  "Figure 20.2. Every key depends on the ECDH secret and on every handshake message.")


def fig_mt_clone():
    mk = "p5-m"
    body = [marker(mk)] + title("random is predictable: 624 outputs reveal the whole generator")
    body += [
        box(110, 110, 170, 56, "624 outputs", False, 13, "e.g. leaked session IDs"),
        path("M195 110 H245", arrow=mk),
        box(330, 110, 150, 56, "untemper", True, 13, "invert 4 shift-XORs"),
        path("M405 110 H455", arrow=mk),
        box(540, 110, 150, 56, "internal state", True, 13, "624 × 32 bits"),
        path("M540 138 V180", arrow=mk),
        box(540, 206, 210, 48, "every future output", True),
        text(24, 266, "Use the secrets module (or os.urandom) for keys, tokens and nonces: it reads the OS's CSPRNG.", 12, DIM),
    ]
    return figure(svg(760, 286, "Cloning the Mersenne Twister", body),
                  "Figure 21.1. A statistical PRNG is not a cryptographic one.")


def fig_timing():
    secret = "8c1f"
    guesses = ["0000", "8000", "8c00", "8c10", "8c1f"]
    body = title("An early-exit comparison takes longer the more leading characters match",
                 "Simulated cost of comparing each guess with the secret tag 8c1f, one unit per character checked")
    for i, g in enumerate(guesses):
        n = 0
        for a, b in zip(g, secret):
            n += 1
            if a != b:
                break
        y = 86 + i * 36
        body.append(text(150, y + 5, f'guess "{g}"', 12.5, INK, anchor="end", mono=True))
        body.append(rect(170, y - 11, n * 120, 22, fill=ACC if n == 4 and g == secret else DIM, stroke="none", opacity=0.5, rx=3))
        body.append(text(178 + n * 120, y + 5, f"{n} step{'s' if n > 1 else ''}" + (", match" if g == secret else ""), 11.5, DIM))
    body.append(text(24, 286, "The attacker learns the tag one character at a time: 16 + 16 + 16 + 16 tries instead of 16⁴.", 12, DIM))
    return figure(svg(760, 306, "Timing leak from early-exit comparison", body),
                  "Figure 21.2. Use a constant-time comparison such as hmac.compare_digest.")


# ---------------------------------------------------------------- Part VI ---
def fig_schnorr():
    mk = "p6-s"
    px, vx = 150, 610
    body = [marker(mk)] + title("Schnorr's protocol: prove you know x with y = gˣ, without revealing x")
    body.append(box(px, 72, 160, 40, "Prover (knows x)", True))
    body.append(box(vx, 72, 160, 40, "Verifier (knows y)", True))
    body.append(line(px, 92, px, 300, stroke=GRID))
    body.append(line(vx, 92, vx, 300, stroke=GRID))
    steps = [(140, "→", "commit: t = gʳ", "random r, fresh each time"),
             (200, "←", "challenge: random c", ""),
             (260, "→", "response: s = r + c·x mod q", "")]
    for y, d, lab, sub in steps:
        if d == "→":
            body.append(line(px, y, vx, y, arrow=mk, sw=1.5))
        else:
            body.append(line(vx, y, px, y, arrow=mk, sw=1.5))
        body.append(text(380, y - 8, lab, 13, INK, 600, "middle"))
        if sub:
            body.append(text(380, y + 14, sub, 10.5, DIM, anchor="middle"))
    body.append(text(vx + 10, 300, "accept if", 11.5, DIM))
    body.append(text(vx + 10, 316, "gˢ = t · yᶜ", 13, ACC, 600))
    body.append(text(24, 352, "Fiat–Shamir: let c = Hash(t, message) instead of asking the verifier, and the transcript is a signature.", 12, DIM))
    return figure(svg(760, 372, "Schnorr identification protocol", body),
                  "Figure 22.1. Commit, challenge, response: the shape of most zero-knowledge proofs.")


def fig_lattice():
    body = title("One lattice, two bases: short vectors make problems easy, long ones hide them")
    b_good = [(2, 0.4), (0.6, 2)]
    b_bad = [(b_good[0][0] * 2 + b_good[1][0], b_good[0][1] * 2 + b_good[1][1]),
             (b_good[0][0] + b_good[1][0], b_good[0][1] + b_good[1][1])]       # determinant 1: same lattice
    for panel, (ox, basis, lab) in enumerate([(24, b_good, "good basis: short, nearly orthogonal"), (400, b_bad, "bad basis: same points, long skewed vectors")]):
        cx, cy, sc = ox + 168, 230, 26
        body.append(rect(ox, 70, 336, 320, rx=6, stroke=GRID))
        body.append(text(ox + 168, 90, lab, 12, INK, 600, "middle"))
        for i in range(-8, 9):
            for j in range(-8, 9):
                x = i * b_good[0][0] + j * b_good[1][0]
                y = i * b_good[0][1] + j * b_good[1][1]
                X, Y = cx + x * sc, cy - y * sc
                if ox + 8 < X < ox + 328 and 100 < Y < 384:
                    body.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="2.6" style="{s(fill=DIM)}"/>')
        mk = f"p6-l{panel}"
        body.append(marker(mk, ACC))
        for vx, vy in basis:
            X, Y = cx + vx * sc, cy - vy * sc
            body.append(line(cx, cy, X, Y, stroke=ACC, sw=2.2, arrow=mk))
    body.append(text(24, 416, "Finding the shortest vector, or the lattice point closest to a target, is hard in high dimensions given only a bad basis.", 12, DIM))
    return figure(svg(760, 436, "A lattice with a good and a bad basis", body),
                  "Figure 23.1. Lattice cryptography: the private key is a good basis; the public key is a bad one.")


def fig_lwe_noise():
    import lwe
    rng = random.Random(7)
    orig = lwe.secrets.randbelow
    lwe.secrets.randbelow = lambda k: rng.randrange(k)
    try:
        s_, pub = lwe.keygen()
        vals = []
        for i in range(400):
            bit = i % 2
            vals.append((bit, (lwe.noise_of(s_, lwe.encrypt(pub, bit), bit) + bit * (lwe.Q // 2)) % lwe.Q))
    finally:
        lwe.secrets.randbelow = orig
    q = lwe.Q
    body = title("Decryption lands near 0 for a 0 bit and near q/2 for a 1 bit",
                 "v − ⟨u, s⟩ mod 3329 for 400 toy LWE ciphertexts; the noise is tiny compared with the gap")
    x0, w, y0 = 40, 680, 200
    X = lambda v: x0 + v / q * w
    body.append(rect(X(q / 4), 70, X(3 * q / 4) - X(q / 4), 160, fill=ACC, stroke="none", opacity=0.06, rx=0))
    body.append(text(X(q / 2), 88, "decrypts to 1", 11.5, ACC, 600, "middle"))
    body.append(text(X(q / 8), 88, "decrypts to 0", 11.5, DIM, 600, "middle"))
    body.append(text(X(7 * q / 8), 88, "decrypts to 0", 11.5, DIM, 600, "middle"))
    body.append(line(x0, y0, x0 + w, y0, stroke=DIM))
    for t in (0, q // 4, q // 2, 3 * q // 4, q):
        body.append(line(X(t), y0, X(t), y0 + 6, stroke=DIM))
        body.append(text(X(t), y0 + 22, {0: "0", q // 4: "q/4", q // 2: "q/2", 3 * q // 4: "3q/4", q: "q"}[t], 11.5, DIM, anchor="middle"))
    from collections import Counter
    cnt = Counter((b, v // 8) for b, v in vals)
    top = max(cnt.values())
    for (b, k), c in cnt.items():
        hgt = 80 * c / top
        body.append(rect(X(k * 8), y0 - hgt, max(3, X(8) - X(0)), hgt, fill=ACC if b else INK, stroke="none", opacity=0.8, rx=0))
    body.append(text(X(q / 2) + 8, y0 - 60, "all 200 ones land here", 11, ACC))
    body.append(text(X(0) + 8, y0 - 60, "zeros: just above 0 …", 11, INK))
    body.append(text(X(q) - 8, y0 - 60, "… or just below q", 11, INK, anchor="end"))
    return figure(svg(760, 240, "LWE decryption noise", body),
                  "Figure 23.2. Too much noise would push values across the q/4 boundaries and cause errors; real schemes bound it.")


def fig_shamir():
    body = title("Three points fix a parabola, and the secret is where it crosses x = 0",
                 "Shamir 3-of-5 sharing, drawn over the reals for clarity (real shares live mod a prime)")
    a0, a1, a2 = 6.0, 3.0, -0.6
    f = lambda x: a0 + a1 * x + a2 * x * x
    x0, y0, sx, sy = 70, 330, 110, 22
    X = lambda x: x0 + x * sx
    Y = lambda y: y0 - y * sy
    body.append(line(X(0), Y(0), X(5.6), Y(0), stroke=DIM))
    body.append(line(X(0), Y(-1), X(0), Y(11), stroke=DIM))
    pts = " L".join(f"{X(x / 20):.1f},{Y(f(x / 20)):.1f}" for x in range(0, 113))
    body.append(path("M" + pts, stroke=ACC, sw=2))
    for i in range(1, 6):
        used = i in (1, 3, 4)
        body.append(f'<circle cx="{X(i):.1f}" cy="{Y(f(i)):.1f}" r="7" style="{s(fill=ACC if used else "none", stroke=ACC, stroke_width=2)}"/>')
        body.append(text(X(i), Y(f(i)) - 14, f"share {i}", 11.5, INK if used else DIM, 600 if used else 400, "middle"))
        body.append(text(X(i), Y(0) + 18, str(i), 11.5, DIM, anchor="middle"))
    body.append(f'<circle cx="{X(0):.1f}" cy="{Y(a0):.1f}" r="8" style="{s(fill=WARN, stroke=WARN)}"/>')
    body.append(text(X(0) + 14, Y(a0) + 4, "secret = f(0)", 13, WARN, 600))
    body.append(text(150, 262, "Any 3 shares → the parabola → the secret.", 12, INK))
    body.append(text(150, 282, "2 shares fit every possible secret equally well.", 12, DIM))
    return figure(svg(760, 370, "Shamir secret sharing as a parabola", body),
                  "Figure 24.1. A degree t − 1 polynomial needs t points; t − 1 points reveal nothing.")


def fig_secure_sum():
    body = title("Secure sum: three salaries added without anyone seeing another's",
                 "Each person splits their value into 3 random shares that add up to it (mod p), and sends one share to each")
    people = [("Alice", 70), ("Bob", 50), ("Carol", 60)]
    shares = [[23, -9, 56], [-31, 64, 17], [12, 30, 18]]
    x0, cw = 200, 140
    for j, (n, _) in enumerate(people):
        body.append(text(x0 + j * cw + cw / 2, 82, f"held by {n}", 12, INK, 600, "middle"))
    for i, (n, v) in enumerate(people):
        y = 110 + i * 44
        body.append(text(x0 - 16, y + 5, f"{n}: {v} =", 13, INK, 600, "end"))
        for j in range(3):
            body.append(rect(x0 + j * cw + 10, y - 14, cw - 20, 28, rx=5, stroke=GRID, fill=ACC if i == j else "none", opacity=0.12))
            body.append(text(x0 + j * cw + cw / 2, y + 5, str(shares[i][j]), 13, INK, anchor="middle", mono=True))
        assert sum(shares[i]) == v
    y = 110 + 3 * 44
    body.append(line(x0, y - 18, x0 + 3 * cw, y - 18, stroke=DIM))
    sums = [sum(shares[i][j] for i in range(3)) for j in range(3)]
    body.append(text(x0 - 16, y + 5, "column sums:", 12.5, DIM, anchor="end"))
    for j in range(3):
        body.append(text(x0 + j * cw + cw / 2, y + 5, str(sums[j]), 13, INK, 600, "middle", mono=True))
    body.append(text(x0 + 3 * cw + 20, y + 5, f"→ total {sum(sums)}", 14, ACC, 600))
    body.append(text(24, y + 46, "Each person publishes only their column sum. Any single column is random noise; the total is exact.", 12, DIM))
    return figure(svg(760, y + 66, "Additive secret sharing for a secure sum", body),
                  "Figure 24.2. Multi-party computation in its simplest form (numbers kept small here for reading).")


FIGS = {
    "salt": fig_salt, "pbkdf2": fig_pbkdf2, "hkdf": fig_hkdf, "chain": fig_chain,
    "tls-handshake": fig_tls_handshake, "key-schedule": fig_key_schedule, "mt-clone": fig_mt_clone,
    "timing": fig_timing, "schnorr": fig_schnorr, "lattice": fig_lattice, "lwe-noise": fig_lwe_noise,
    "shamir": fig_shamir, "secure-sum": fig_secure_sum,
}
