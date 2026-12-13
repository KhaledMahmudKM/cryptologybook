"""figs_part3.py — figures for Part III, public-key basics."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
from svgkit import INK, DIM, GRID, ACC, TINT, WARN, s, text, rect, line, path, marker, box, svg, figure, title  # noqa: E402


def fig_dh_flow():
    p, g, a, b = 23, 5, 6, 15
    A, B = pow(g, a, p), pow(g, b, p)
    sA, sB = pow(B, a, p), pow(A, b, p)
    mk = "p3-dh"
    W, H, ca, cb = 220, 48, 134, 626
    body = [marker(mk)] + title(f"Both sides reach g^(ab) = {sA}; Eve sees only p, g, A and B",
                                f"Public: p = {p}, g = {g}. Secrets: a = {a}, b = {b}")
    body.append(rect(260, 60, 240, 300, fill=TINT, stroke="none"))
    body.append(text(380, 82, "Public channel", 13, INK, 600, "middle"))
    body.append(text(ca, 82, "Alice", 15, INK, 600, "middle"))
    body.append(text(cb, 82, "Bob", 15, INK, 600, "middle"))
    rows = [(116, f"secret a = {a}", f"secret b = {b}", False),
            (196, f"A = 5^{a} mod 23 = {A}", f"B = 5^{b} mod 23 = {B}", False),
            (276, f"B^a = {B}^{a} mod 23 = {sA}", f"A^b = {A}^{b} mod 23 = {sB}", True)]
    for y, la, lb, main in rows:
        body.append(box(ca, y, W, H, la, main))
        body.append(box(cb, y, W, H, lb, main))
    for x in (ca, cb):
        body.append(path(f"M{x} {116 + H / 2} V{196 - H / 2}", arrow=mk))
        body.append(path(f"M{x} {196 + H / 2} V{276 - H / 2}", arrow=mk))
    body.append(path(f"M{ca + W / 2} 196 L{cb - W / 2} 276", arrow=mk))
    body.append(path(f"M{cb - W / 2} 196 L{ca + W / 2} 276", arrow=mk))
    body.append(text(272, 190, f"A = {A}", 11.5, DIM))
    body.append(text(488, 190, f"B = {B}", 11.5, DIM, anchor="end"))
    body.append(text(380, 330, "Eve needs a or b:", 11.5, DIM, anchor="middle"))
    body.append(text(380, 346, "a discrete logarithm", 11.5, DIM, anchor="middle"))
    return figure(svg(760, 376, "Diffie-Hellman with small numbers", body),
                  "Figure 9.1. Diffie–Hellman with p = 23 and g = 5.")


def fig_dlog_scatter():
    p, g = 101, 2
    body = title("Multiplying is predictable; exponentiating looks random",
                 "Left: k·2 mod 101 (additive group, easy to invert). Right: 2^k mod 101 (discrete log, hard)")
    for panel, (ox, lab, f) in enumerate([(40, "y = 2k mod 101", lambda k: 2 * k % p), (420, "y = 2^k mod 101", lambda k: pow(g, k, p))]):
        size = 300
        X = lambda k: ox + 20 + k / 100 * size
        Y = lambda v: 80 + size - v / 100 * size
        body.append(rect(ox + 20, 80, size, size, rx=0, stroke=GRID))
        body.append(text(ox + 20 + size / 2, 72, lab, 12, INK, 600, "middle"))
        for k in range(1, 101):
            body.append(f'<circle cx="{X(k):.1f}" cy="{Y(f(k)):.1f}" r="2.6" style="{s(fill=ACC if panel else DIM)}"/>')
        body.append(text(ox + 20 + size / 2, 80 + size + 18, "k", 11.5, DIM, anchor="middle"))
    return figure(svg(760, 410, "Scatter of 2k and 2 to the k, mod 101", body),
                  "Figure 9.2. Knowing y on the right tells you nothing useful about k.")


def fig_mitm():
    mk = "p3-m"
    body = [marker(mk)] + title("Unauthenticated Diffie–Hellman: Mallory runs two exchanges")
    body += [
        box(110, 130, 150, 52, "Alice", False, 15, "thinks she talks to Bob"),
        box(380, 130, 170, 52, "Mallory", True, 15, "in the middle"),
        box(650, 130, 150, 52, "Bob", False, 15, "thinks he talks to Alice"),
        path("M185 120 H295", arrow=mk), path("M295 140 H185", arrow=mk),
        path("M465 120 H575", arrow=mk), path("M575 140 H465", arrow=mk),
        text(240, 110, "A", 11.5, DIM, anchor="middle"), text(240, 160, "M₁", 11.5, DIM, anchor="middle"),
        text(520, 110, "M₂", 11.5, DIM, anchor="middle"), text(520, 160, "B", 11.5, DIM, anchor="middle"),
        text(240, 200, "key k₁ shared with Mallory", 11.5, DIM, anchor="middle"),
        text(520, 200, "key k₂ shared with Mallory", 11.5, DIM, anchor="middle"),
        text(24, 244, "Mallory decrypts with k₁, reads or edits, re-encrypts with k₂. The fix: sign the public values (Chapter 19).", 12, DIM),
    ]
    return figure(svg(760, 264, "Man in the middle", body),
                  "Figure 9.3. Diffie–Hellman alone gives secrecy only against a passive Eve.")


def fig_rsa_keygen():
    mk = "p3-k"
    body = [marker(mk)] + title("RSA key generation with p = 61 and q = 53")
    steps = [("pick primes", "p = 61, q = 53"), ("n = p·q", "n = 3233"), ("φ(n) = (p−1)(q−1)", "φ = 3120"),
             ("pick e, gcd(e, φ) = 1", "e = 17"), ("d = e⁻¹ mod φ", "d = 2753")]
    w, gap = 136, 12
    for i, (a, b) in enumerate(steps):
        cx = 24 + w / 2 + i * (w + gap)
        body.append(box(cx, 110, w, 60, a, i in (1, 4), 12, b))
        if i < 4:
            body.append(path(f"M{cx + w / 2} 110 H{cx + w / 2 + gap}", arrow=mk))
    body.append(rect(24 + 1 * (w + gap), 168, 3 * w + 2 * gap - (w + gap) + w, 0.01, stroke="none"))
    body.append(text(24 + 1.5 * (w + gap) + w / 2 - (w + gap) / 2, 172, "public key (n, e) = (3233, 17)", 12, ACC, 600, "middle"))
    body.append(text(24 + 4 * (w + gap) + w / 2, 172, "private key d = 2753", 12, WARN, 600, "middle"))
    body.append(text(24, 210, "Security rests on p and q staying secret: anyone who factors n can compute φ and then d.", 12, DIM))
    return figure(svg(760, 230, "RSA key generation", body),
                  "Figure 10.1. The textbook RSA example, step by step.")


def fig_rsa_cycle():
    mk = "p3-c"
    n, e, d, m = 3233, 17, 2753, 65
    c = pow(m, e, n)
    body = [marker(mk)] + title(f"Encrypt with e, decrypt with d: {m} → {c} → {m}")
    body += [
        box(140, 120, 180, 56, f"m = {m}", False, 15, "message as a number < n"),
        box(620, 120, 180, 56, f"c = {c}", True, 15, "ciphertext"),
        path("M230 104 C 330 60, 430 60, 530 104", arrow=mk),
        text(380, 64, f"c = m^e mod n = {m}^{e} mod {n}", 12, INK, 600, "middle", mono=True),
        path("M530 136 C 430 180, 330 180, 230 136", arrow=mk),
        text(380, 192, f"m = c^d mod n = {c}^{d} mod {n}", 12, INK, 600, "middle", mono=True),
        text(24, 232, "It works because e·d ≡ 1 (mod φ(n)), so (m^e)^d = m^(1 + kφ) ≡ m by Euler's theorem.", 12, DIM),
    ]
    return figure(svg(760, 252, "RSA encryption and decryption", body),
                  "Figure 10.2. Swap the roles of e and d and you have a signature.")


def fig_bsgs():
    n, m = 100, 10
    body = title("Baby-step giant-step: meet in the middle in about 2√n steps",
                 "To find x < 100: store g⁰ … g⁹ (baby steps), then step from h backwards by g¹⁰ until you land in the table")
    x0, w, y = 40, 680, 120
    X = lambda v: x0 + v / n * w
    body.append(line(X(0), y, X(n), y, stroke=DIM))
    for v in range(0, n + 1, 10):
        body.append(line(X(v), y - 5, X(v), y + 5, stroke=DIM))
        body.append(text(X(v), y + 22, str(v), 11, DIM, anchor="middle"))
    for j in range(m):
        body.append(f'<circle cx="{X(j):.1f}" cy="{y}" r="4" style="{s(fill=ACC)}"/>')
    x = 73
    mk = "p3-b"
    body.append(marker(mk, ACC))
    body.append(f'<circle cx="{X(x):.1f}" cy="{y}" r="6" style="{s(fill="none", stroke=INK, stroke_width=2)}"/>')
    body.append(text(X(x), y - 40, "h = g^73", 12, INK, 600, "middle"))
    pos = x
    for i in range(7):
        nxt = pos - m
        body.append(path(f"M{X(pos):.1f} {y - 8} Q {X(pos - 5):.1f} {y - 30} {X(nxt):.1f} {y - 10}", stroke=DIM, arrow=mk))
        pos = nxt
    body.append(text(X(3), y + 46, "lands on baby step 3 after 7 giant steps: x = 7·10 + 3 = 73", 12, INK, 600, "start"))
    body.append(text(X(0), y + 70, "baby steps (stored)", 11.5, ACC, 600))
    return figure(svg(760, 210, "Baby-step giant-step", body),
                  "Figure 11.1. Time and memory both about √n: for n = 2²⁵⁶ that is 2¹²⁸, out of reach.")


def fig_rho():
    p, c, x0 = 101, 1, 2
    seq, seen = [], {}
    x = x0
    while x not in seen:
        seen[x] = len(seq)
        seq.append(x)
        x = (x * x + c) % p
    mu, lam = seen[x], len(seq) - seen[x]
    body = title(f"Pollard's ρ: x → x² + 1 mod 101 runs into a cycle",
                 f"Starting at 2: a tail of {mu} steps, then a cycle of length {lam}. Found from n = 10403 without knowing 101")
    mk = "p3-r"
    body.append(marker(mk))
    cx, cy, R = 380, 150, 70
    pts = []
    tail_top = cy + R
    for i in range(mu):
        pts.append((cx - 0 + (mu - i) * 0, tail_top + (mu - i) * 40))
    pts = [(cx, tail_top + 32 * (mu - i)) for i in range(mu)]
    for k in range(lam):
        a = math.radians(90 + k * 360 / lam)
        pts.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    for i in range(len(seq)):
        j = i + 1 if i + 1 < len(seq) else mu
        (x1, y1), (x2, y2) = pts[i], pts[j]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        body.append(line(x1 + dx / L * 14, y1 + dy / L * 14, x2 - dx / L * 14, y2 - dy / L * 14, arrow=mk))
    for i, ((x, y), v) in enumerate(zip(pts, seq)):
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" style="{s(fill=ACC if i == mu else "none", fill_opacity=0.18, stroke=ACC if i >= mu else DIM, stroke_width=1.5)}"/>')
        body.append(text(x, y + 4, str(v), 11, INK, 600, "middle"))
    H = int(tail_top + 32 * mu + 36)
    body.append(text(560, 120, "The sequence mod p repeats after", 12, DIM))
    body.append(text(560, 138, "about √p steps (birthday bound).", 12, DIM))
    body.append(text(560, 166, "Working mod n, gcd(xᵢ − x₂ᵢ, n)", 12, DIM))
    body.append(text(560, 184, "reveals p when the cycle closes.", 12, DIM))
    return figure(svg(760, H, "Pollard rho shape", body),
                  "Figure 11.2. The tail and loop look like the Greek letter ρ, hence the name.")


FIGS = {"dh-flow": fig_dh_flow, "dlog-scatter": fig_dlog_scatter, "mitm": fig_mitm,
        "rsa-keygen": fig_rsa_keygen, "rsa-cycle": fig_rsa_cycle, "bsgs": fig_bsgs, "rho": fig_rho}
