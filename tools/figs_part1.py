"""figs_part1.py — figures for Part I, Foundations."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
from classical import SAMPLE, caesar, frequencies, vigenere, guess_key_length  # noqa: E402
from nt import modpow  # noqa: E402
from svgkit import INK, DIM, GRID, ACC, TINT, WARN, s, text, rect, line, path, marker, box, svg, figure, title  # noqa: E402


def fig_actors():
    mk = "p1-arrow"
    body = [marker(mk)] + title("Eve can only listen; Mallory can change what Bob receives")
    body += [
        box(110, 130, 150, 56, "Alice", True, 15, "sender"),
        box(650, 130, 150, 56, "Bob", True, 15, "receiver"),
        line(185, 130, 575, 130, arrow=mk),
        text(380, 120, "ciphertext over an open channel", 11.5, DIM, anchor="middle"),
        box(260, 250, 170, 56, "Eve", False, 15, "passive: reads"),
        box(500, 250, 170, 56, "Mallory", False, 15, "active: alters, injects"),
        line(260, 222, 260, 136, dash="4 4"),
        path("M500 222 V150", arrow=mk, dash="4 4"),
        text(270, 185, "copies", 11.5, DIM),
        text(510, 185, "replays, modifies", 11.5, DIM),
        text(24, 316, "Confidentiality defeats Eve. Integrity and authentication defeat Mallory.", 13, INK),
    ]
    return figure(svg(760, 336, "Alice, Bob, Eve and Mallory", body),
                  "Figure 1.1. The cast. Encryption alone stops Eve, not Mallory.")


def fig_brute_force():
    # time to try every key at 10^12 guesses per second
    rows = [(40, "1990s export crypto"), (56, "DES"), (64, ""), (80, ""), (128, "AES-128"), (256, "AES-256")]
    left, w = 150, 540
    body = title("Each extra key bit doubles the work", "Time to try every key at a trillion (10¹²) guesses per second, log scale")
    lo, hi = -2, 70   # log10 seconds range
    X = lambda v: left + (v - lo) / (hi - lo) * w
    for tick, lab in [(0, "1 s"), (math.log10(86400 * 365), "1 year"), (math.log10(86400 * 365 * 1.38e10), "age of universe")]:
        body.append(line(X(tick), 70, X(tick), 80 + 40 * len(rows), stroke=GRID, dash="4 4"))
        body.append(text(X(tick), 66, lab, 11.5, DIM, anchor="middle"))
    for i, (bits, note) in enumerate(rows):
        y = 100 + 40 * i
        secs = bits * math.log10(2) - 12
        body.append(text(left - 12, y + 4, f"{bits}-bit key", 13, INK, anchor="end"))
        body.append(rect(left, y - 10, max(2, X(min(secs, hi)) - left), 20, fill=ACC if bits >= 128 else DIM, stroke="none", opacity=0.35 if bits < 128 else 0.6, rx=3))
        label = f"10^{secs:.0f} s" if secs > 6 else (f"{10**secs:,.0f} s" if secs >= 0 else f"{10**secs:.2f} s")
        body.append(text(X(min(secs, hi)) + 8, y + 4, label + (f"  ({note})" if note else ""), 11.5, DIM))
    return figure(svg(760, 120 + 40 * len(rows), "Brute-force time by key size", body),
                  "Figure 1.2. Brute force on a log scale. 128-bit keys are out of reach of any conceivable computer.")


def fig_caesar_strip():
    body = title("Caesar with shift 3: every letter moves three places")
    x0, dx = 100, 24
    for i in range(26):
        x = x0 + i * dx
        top, bot = chr(65 + i), chr(65 + (i + 3) % 26)
        body.append(rect(x - 10, 70, 20, 26, rx=4, stroke=GRID, fill=ACC if top in "ATCK" else "none", opacity=0.18))
        body.append(text(x, 88, top, 13, INK, 600, "middle", mono=True))
        body.append(line(x, 98, x, 146, stroke=ACC if top in "ATCK" else GRID))
        body.append(rect(x - 10, 150, 20, 26, rx=4, stroke=GRID, fill=ACC if bot in "DWFN" else "none", opacity=0.18))
        body.append(text(x, 168, bot, 13, INK, 600, "middle", mono=True))
    body.append(text(24, 88, "plain", 11.5, DIM))
    body.append(text(24, 168, "cipher", 11.5, DIM))
    body.append(text(24, 210, "ATTACK → DWWDFN", 13, INK, 600, mono=True))
    body.append(text(230, 210, "Only 25 useful keys: try them all and read the one that makes sense.", 11.5, DIM))
    return figure(svg(760, 230, "Caesar shift by three", body),
                  "Figure 2.1. The Caesar cipher as two alphabet strips.")


def fig_freq_bars():
    p = frequencies(SAMPLE)
    c = frequencies(caesar(SAMPLE, 7))
    body = title("A shift moves the bars but keeps their shape", "Letter frequencies (%) of a 600-letter paragraph, before and after a Caesar shift of 7")
    left, bw, top1, top2, hscale = 40, 26, 80, 230, 7
    for row, (data, y0, lab) in enumerate([(p, top1 + 110, "plaintext"), (c, top2 + 110, "ciphertext")]):
        body.append(text(left, y0 - 118, lab, 11.5, DIM, 600))
        for i, v in enumerate(data):
            x = left + i * bw
            hi = chr(65 + i) in ("E", "T") if row == 0 else chr(65 + i) in ("L", "A")
            body.append(rect(x + 3, y0 - v * hscale, bw - 6, v * hscale, fill=ACC if hi else DIM, stroke="none", opacity=0.8 if hi else 0.35, rx=2))
            body.append(text(x + bw / 2, y0 + 14, chr(65 + i), 11, DIM, anchor="middle", mono=True))
        body.append(line(left, y0, left + 26 * bw, y0, stroke=GRID))
    body.append(text(left + 26 * bw + 6, top1 + 40, "E, T", 11.5, INK, 600))
    body.append(text(left + 26 * bw + 6, top2 + 40, "→ L, A", 11.5, INK, 600))
    return figure(svg(760, 380, "Letter frequency before and after a Caesar shift", body),
                  "Figure 2.2. The tallest ciphertext bar, L, is the plaintext E moved 7 places: the key leaks.")


def fig_ioc():
    v = vigenere(SAMPLE, "LEMON")
    _, scores = guess_key_length(v)
    body = title("The right key length makes every column look like English",
                 "Average index of coincidence of the columns, for each guessed key length (key LEMON, length 5)")
    left, bw, base, hs = 90, 50, 270, 2600
    eng, rnd = 0.066, 0.038
    for val, lab in [(eng, "English 0.066"), (rnd, "random 0.038")]:
        y = base - val * hs
        body.append(line(left, y, left + 12 * bw, y, stroke=GRID, dash="4 4"))
        body.append(text(left - 8, y + 4, lab, 11, DIM, anchor="end"))
    for L in range(1, 13):
        x = left + (L - 1) * bw
        val = scores[L]
        hi = L % 5 == 0
        body.append(rect(x + 8, base - val * hs, bw - 16, val * hs, fill=ACC if hi else DIM, stroke="none", opacity=0.8 if hi else 0.35, rx=2))
        body.append(text(x + bw / 2, base + 16, str(L), 11.5, DIM, anchor="middle"))
    body.append(text(left + 6 * bw, base + 36, "guessed key length", 11.5, DIM, anchor="middle"))
    return figure(svg(760, 320, "Index of coincidence by key length", body),
                  "Figure 2.3. Lengths 5 and 10 stand out, so the key has 5 letters.")


def fig_clock():
    cx, cy, R = 190, 190, 120
    body = title("Arithmetic mod 12 wraps around like a clock")
    body.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" style="{s(fill="none", stroke=DIM, stroke_width=1.5)}"/>')
    for h in range(12):
        a = math.radians(-90 + h * 30)
        x, y = cx + (R - 22) * math.cos(a), cy + (R - 22) * math.sin(a)
        hi = h in (9, 2)
        body.append(text(x, y + 5, str(h), 15 if hi else 13, ACC if hi else INK, 700 if hi else 400, "middle"))
        body.append(line(cx + R * math.cos(a), cy + R * math.sin(a), cx + (R - 8) * math.cos(a), cy + (R - 8) * math.sin(a), stroke=DIM))
    a1, a2 = math.radians(-90 + 9 * 30), math.radians(-90 + 14 * 30)
    r = R + 14
    body.append(marker("p1-clock"))
    body.append(path(f"M{cx + r * math.cos(a1):.1f} {cy + r * math.sin(a1):.1f} A{r} {r} 0 0 1 {cx + r * math.cos(a2):.1f} {cy + r * math.sin(a2):.1f}", stroke=ACC, sw=2, arrow="p1-clock"))
    body.append(text(cx, cy + 5, "+5", 15, ACC, 600, "middle"))
    tx = 380
    for i, (a, b) in enumerate([("9 + 5 = 14", "≡ 2 (mod 12)"), ("17 mod 5", "= 2"), ("−3 mod 12", "= 9"), ("a ≡ b (mod n)", "n divides a − b")]):
        body.append(text(tx, 110 + 44 * i, a, 15, INK, 600, mono=True))
        body.append(text(tx + 190, 110 + 44 * i, b, 13, DIM, mono=True))
    return figure(svg(760, 340, "Clock arithmetic mod 12", body),
                  "Figure 3.1. Working mod n keeps only the remainder after dividing by n.")


def fig_square_multiply():
    base, e, m = 7, 13, 11
    bits = bin(e)[2:]
    body = title("7¹³ mod 11 in four squarings and three multiplies",
                 "Read the exponent 13 = 1101 in binary from the left: square for each bit, multiply by 7 when the bit is 1")
    r, x = 1, 60
    steps = []
    for b in bits:
        sq = r * r % m
        steps.append(("square", f"{r}² = {r * r} ≡ {sq}"))
        r = sq
        if b == "1":
            mu = r * base % m
            steps.append(("× 7", f"{r} · 7 = {r * base} ≡ {mu}"))
            r = mu
    mk = "p1-sm"
    body.append(marker(mk))
    w, gap = 96, 6
    for i, (op, calc) in enumerate(steps):
        cx = 72 + i * (w + gap)
        main = i == len(steps) - 1
        body.append(box(cx, 130, w, 56, op, main, 13, calc.split("≡")[1].strip(), mono=False))
        body.append(text(cx, 182, calc, 10.5, DIM, anchor="middle", mono=True))
    # bit labels
    k = 0
    for b in bits:
        cx = 72 + k * (w + gap)
        span = 2 if b == "1" else 1
        body.append(text(cx + (span - 1) * (w + gap) / 2, 86, f"bit {b}", 11.5, ACC, 600, "middle"))
        k += span
    body.append(text(24, 226, f"Result: 7¹³ mod 11 = {modpow(7, 13, 11)}. A 2048-bit exponent needs about 3000 steps, not 2²⁰⁴⁸.", 13, INK))
    return figure(svg(760, 250, "Square and multiply", body),
                  "Figure 3.2. Square-and-multiply: the same idea as double-and-add on elliptic curves.")


def fig_mult_table():
    p = 7
    body = title("Mod 7, every row holds each non-zero value once, so every value has an inverse",
                 "Multiplication table of {1, …, 6} mod 7. Shaded cells are the 1s: a · b ≡ 1 means b = a⁻¹")
    c, x0, y0 = 46, 220, 80
    for i in range(1, p):
        body.append(text(x0 - c / 2, y0 + (i - 0.5) * c + c / 2 + 5, str(i), 13, DIM, 600, "middle"))
        body.append(text(x0 + (i - 0.5) * c, y0 - 8 + c / 2 - 10, str(i), 13, DIM, 600, "middle"))
    for a in range(1, p):
        for b in range(1, p):
            v = a * b % p
            x, y = x0 + (b - 1) * c, y0 + 20 + (a - 1) * c
            body.append(rect(x, y, c - 4, c - 4, rx=5, stroke=GRID, fill=ACC if v == 1 else "none", opacity=0.2))
            body.append(text(x + (c - 4) / 2, y + (c - 4) / 2 + 5, str(v), 15, INK, 600 if v == 1 else 400, "middle"))
    body.append(text(x0 - 46, y0 + 6, "×", 15, DIM, 600, "middle"))
    return figure(svg(760, 380, "Multiplication table mod 7", body),
                  "Figure 4.1. ℤ₇* is a group: closed, with identity 1 and an inverse in every row.")


def fig_power_rings():
    p = 7
    body = title("3 generates all of ℤ₇*; 2 only reaches a subgroup of size 3")
    mk = "p1-ring"
    body.append(marker(mk))
    for gi, (g, cx) in enumerate([(3, 200), (2, 560)]):
        cy, R = 222, 104
        seq, x = [], 1
        while True:
            x = x * g % p
            seq.append(x)
            if x == 1:
                break
        n = len(seq)
        body.append(text(cx, 74, f"powers of {g} mod 7: order {n}", 13, INK, 600, "middle"))
        pts = []
        for k, v in enumerate(seq):
            a = math.radians(-90 + k * 360 / n)
            pts.append((cx + R * math.cos(a), cy + R * math.sin(a), v, k + 1))
        for k in range(n):
            x1, y1 = pts[k][:2]
            x2, y2 = pts[(k + 1) % n][:2]
            dx, dy = x2 - x1, y2 - y1
            L = math.hypot(dx, dy)
            body.append(line(x1 + dx / L * 22, y1 + dy / L * 22, x2 - dx / L * 22, y2 - dy / L * 22, arrow=mk))
        for x, y, v, k in pts:
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="18" style="{s(fill=ACC if v == 1 else "none", fill_opacity=0.15, stroke=ACC if gi == 0 else DIM, stroke_width=1.5)}"/>')
            body.append(text(x, y + 5, str(v), 15, INK, 600, "middle"))
            body.append(text(x, y + 36 if y > cy else y - 26, f"{g}^{k}", 11, DIM, anchor="middle"))
    body.append(text(380, 396, "Orders divide the group size 6 (Lagrange): 3 has order 6, 2 has order 3.", 13, INK, anchor="middle"))
    return figure(svg(760, 416, "Powers of 3 and 2 mod 7", body),
                  "Figure 4.2. A generator walks through every element before returning to 1.")


FIGS = {
    "actors": fig_actors, "brute-force": fig_brute_force, "caesar-strip": fig_caesar_strip,
    "freq-bars": fig_freq_bars, "ioc": fig_ioc, "clock": fig_clock,
    "square-multiply": fig_square_multiply, "mult-table": fig_mult_table, "power-rings": fig_power_rings,
}
