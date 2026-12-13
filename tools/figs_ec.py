"""figs_ec.py — figures for Part IV, elliptic curves."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
from ec import TOY, G, N, INF  # noqa: E402
from svgkit import INK, DIM, GRID, ACC, TINT, s, text, svg, figure  # noqa: E402


def fig_chord_tangent():
    r0 = -1.324718  # real root of x^3 - x + 1
    sx = lambda x: 20 + (x + 1.7) / 3.8 * 316
    sy = lambda y: 248 - y * 58
    f = lambda x: math.sqrt(max(0.0, x ** 3 - x + 1))
    xs = [r0 + (2 - r0) * (i / 120) ** 2 for i in range(121)]
    up = [f"{sx(x):.1f},{sy(f(x)):.1f}" for x in xs][::-1]
    dn = [f"{sx(x):.1f},{sy(-f(x)):.1f}" for x in xs]
    curve_d = "M" + " L".join(up + dn)

    def frame():
        return (f'<line x1="20" x2="336" y1="{sy(0)}" y2="{sy(0)}" style="{s(stroke=GRID)}"/>'
                f'<line x1="{sx(0):.1f}" x2="{sx(0):.1f}" y1="84" y2="412" style="{s(stroke=GRID)}"/>'
                f'<path d="{curve_d}" style="{s(fill="none", stroke=DIM, stroke_width=2)}"/>')

    def dot(x, y, kind):
        if kind == "res":
            st = s(fill=ACC, stroke=ACC, stroke_width=1.5)
            r = 6.5
        elif kind == "hollow":
            st = s(fill="none", stroke=INK, stroke_width=1.5)
            r = 5
        else:
            st = s(fill=INK)
            r = 5
        return f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="{r}" style="{st}"/>'

    def dashed(x1, y1, x2, y2):
        return (f'<line x1="{sx(x1):.1f}" y1="{sy(y1):.1f}" x2="{sx(x2):.1f}" y2="{sy(y2):.1f}" '
                f'style="{s(stroke=DIM, stroke_width=1.25, stroke_dasharray="4 4")}"/>')

    def line(x1, y1, x2, y2):
        return (f'<line x1="{sx(x1):.1f}" y1="{sy(y1):.1f}" x2="{sx(x2):.1f}" y2="{sy(y2):.1f}" '
                f'style="{s(stroke=ACC, stroke_width=1.75)}"/>')

    a = [
        '<g transform="translate(24,0)">', frame(), line(-1.7, 1, 2.1, 1), dashed(1, 1, 1, -1),
        dot(-1, 1, "pt"), dot(0, 1, "pt"), dot(1, 1, "hollow"), dot(1, -1, "res"),
        text(20, 80, "Chord: P + Q", weight=600),
        text(sx(-1), sy(1) - 12, "P (−1, 1)", anchor="middle"),
        text(sx(0) + 6, sy(1) - 12, "Q (0, 1)", anchor="middle"),
        text(sx(1) + 12, sy(1) + 22, "third (1, 1)", 11.5, DIM),
        text(sx(1) + 8, sy(0) - 10, "reflect", 11.5, DIM),
        text(sx(1) + 12, sy(-1) + 5, "P + Q = (1, −1)", weight=600),
        text(20, 444, "The line y = 1 meets the curve at x = −1, 0 and 1", 11.5, DIM),
        "</g>",
    ]
    b = [
        '<g transform="translate(400,0)">', frame(), line(-1.7, -1.7, 2.1, 2.1), dashed(-1, -1, -1, 1),
        dot(1, 1, "pt"), dot(-1, -1, "hollow"), dot(-1, 1, "res"),
        text(20, 80, "Tangent: 2P", weight=600),
        text(sx(1) + 12, sy(1) + 18, "P (1, 1)"),
        text(sx(-1) + 12, sy(-1) + 34, "third (−1, −1)", 11.5, DIM),
        text(sx(-1) + 8, sy(0) - 10, "reflect", 11.5, DIM),
        text(sx(-1), sy(1) - 14, "2P = (−1, 1)", weight=600, anchor="middle"),
        text(20, 444, "The tangent y = x touches at P and crosses at (−1, −1)", 11.5, DIM),
        "</g>",
    ]
    body = [text(24, 30, "Draw a line, find the third point, reflect it", 15, weight=600),
            text(24, 50, "The curve y² = x³ − x + 1 over the real numbers", 11.5, DIM)] + a + b
    return figure(svg(760, 464, "Chord and tangent rule on y squared = x cubed minus x plus 1", body),
                  "Figure 12.1. Adding points with a chord (left) and doubling with a tangent (right).")


# ---------------------------------------------------------------------------
def multiples():
    out, R = [], INF
    for k in range(1, N):
        R = TOY.add(R, G)
        out.append((k, R))
    return out


def fig_points():
    X = lambda v: 120 + v * 32
    Y = lambda v: 640 - v * 32
    body = [text(24, 30, "Over F₁₇ the curve becomes 18 scattered points plus O", 15, weight=600),
            text(24, 50, "y² = x³ + 2x + 2 mod 17, each point labelled with its multiple of G = (5, 1)", 11.5, DIM)]
    for i in range(17):
        body.append(f'<line x1="{X(i)}" x2="{X(i)}" y1="{Y(16)}" y2="{Y(0)}" style="{s(stroke=GRID)}"/>')
        body.append(f'<line x1="{X(0)}" x2="{X(16)}" y1="{Y(i)}" y2="{Y(i)}" style="{s(stroke=GRID)}"/>')
        body.append(text(X(i), Y(0) + 22, str(i), 11.5, DIM, anchor="middle"))
        body.append(text(X(0) - 12, Y(i) + 4, str(i), 11.5, DIM, anchor="end"))
    body.append(text(X(8), Y(0) + 48, "x", 13, DIM, anchor="middle"))
    body.append(text(X(0) - 44, Y(8) + 4, "y", 13, DIM, anchor="middle"))
    body.append(f'<line x1="{X(0)}" x2="{X(16)}" y1="{Y(8.5)}" y2="{Y(8.5)}" '
                f'style="{s(stroke=DIM, stroke_width=1.25, stroke_dasharray="6 4")}"/>')
    body.append(text(X(16) + 12, Y(8.5) - 4, "mirror", 11.5, DIM))
    body.append(text(X(16) + 12, Y(8.5) + 11, "y = 8.5", 11.5, DIM))
    for k, (x, y) in multiples():
        g = k == 1
        body.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="{7 if g else 5}" style="{s(fill=ACC if g else INK)}"/>')
        body.append(text(X(x) + 9, Y(y) - 8, f"{k}G", 11.5, INK if g else DIM, 600 if g else 400))
    return figure(svg(760, 712, "The 18 points of the toy curve mod 17 on a grid", body),
                  "Figure 13.1. The toy curve's points. Each column holds zero or two points, mirrored about y = 8.5.")


# ---------------------------------------------------------------------------
def fig_ring():
    cx, cy, R = 380, 340, 220
    ang = lambda k: math.radians(-90 + k * 360 / 19)
    px = lambda k, r: cx + r * math.cos(ang(k))
    py = lambda k, r: cy + r * math.sin(ang(k))

    def side(k):
        c = math.cos(ang(k))
        return "start" if c > 0.2 else "end" if c < -0.2 else "middle"

    def lx(k):
        return px(k, R + 16) + {"start": 10, "end": -10, "middle": 0}[side(k)]

    ra = R - 26
    arc = (f"M{px(0.15, ra):.1f} {py(0.15, ra):.1f} A{ra} {ra} 0 0 1 "
           f"{px(0.85, ra):.1f} {py(0.85, ra):.1f}")
    body = [
        '<defs><marker id="ec-walk-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
        f'markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="{s(fill=DIM)}"/></marker></defs>',
        text(24, 30, "Adding G nineteen times visits every point once and returns to O", 15, weight=600),
        text(24, 50, "The multiples kG on y² = x³ + 2x + 2 mod 17, with G = (5, 1)", 11.5, DIM),
        f'<circle cx="{cx}" cy="{cy}" r="{R}" style="{s(fill="none", stroke=GRID, stroke_width=1.25)}"/>',
        f'<line x1="{cx}" x2="{cx}" y1="{cy - R + 16}" y2="{cy - 34}" style="{s(stroke=GRID, stroke_dasharray="4 4")}"/>',
        f'<line x1="{cx}" x2="{cx}" y1="{cy + 46}" y2="{cy + R - 16}" style="{s(stroke=GRID, stroke_dasharray="4 4")}"/>',
        f'<path d="{arc}" marker-end="url(#ec-walk-arrow)" style="{s(fill="none", stroke=DIM, stroke_width=1.25)}"/>',
        text(px(0.5, R - 46), py(0.5, R - 46) + 4, "+G", 11.5, DIM, anchor="middle"),
        f'<circle cx="{cx}" cy="{cy - R}" r="7" style="{s(fill="none", stroke=INK, stroke_width=1.5)}"/>',
        text(cx, cy - R - 16, "O = 0G = 19G", weight=600, anchor="middle"),
        text(cx, cy - 8, "order n = 19", 15, weight=600, anchor="middle"),
        text(cx, cy + 14, "kG and (19 − k)G mirror", 11.5, DIM, anchor="middle"),
        text(cx, cy + 30, "each other: same x, opposite y", 11.5, DIM, anchor="middle"),
    ]
    for k, (x, y) in multiples():
        g = k == 1
        body.append(f'<circle cx="{px(k, R):.1f}" cy="{py(k, R):.1f}" r="{7 if g else 5}" style="{s(fill=ACC if g else INK)}"/>')
        body.append(text(lx(k), py(k, R + 16) + 4, f"{k}G", weight=600, anchor=side(k)))
        body.append(text(lx(k), py(k, R + 16) + 19, f"({x}, {y})", 11.5, DIM, anchor=side(k)))
    return figure(svg(760, 640, "The 19 multiples of G placed around a ring", body),
                  "Figure 14.1. Clockwise adds G. Points facing each other across the dashed line are negatives.")


# ---------------------------------------------------------------------------
def fig_ecdh():
    W, H, ca, cb, r1, r2, r3 = 212, 48, 130, 630, 116, 192, 268

    def box(cx, cy, words, main=False):
        st = s(fill=ACC, fill_opacity=0.12, stroke=ACC, stroke_width=2) if main else \
            s(fill="none", stroke=DIM, stroke_width=1.25)
        return (f'<rect x="{cx - W / 2}" y="{cy - H / 2}" width="{W}" height="{H}" rx="8" style="{st}"/>'
                + text(cx, cy + 4, words, weight=600 if main else 400, anchor="middle"))

    def arrow(d):
        return (f'<path d="{d}" marker-end="url(#ec-dh-arrow)" '
                f'style="{s(fill="none", stroke=DIM, stroke_width=1.25)}"/>')

    body = [
        '<defs><marker id="ec-dh-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
        f'markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="{s(fill=DIM)}"/></marker></defs>',
        text(24, 30, "Both sides reach abG; an eavesdropper sees only G, A and B", 15, weight=600),
        f'<rect x="260" y="60" width="240" height="296" rx="8" style="{s(fill=TINT)}"/>',
        text(380, 82, "Public channel", weight=600, anchor="middle"),
        text(380, 320, "Eve sees G, A and B.", 11.5, DIM, anchor="middle"),
        text(380, 338, "Finding a or b from them is the ECDLP.", 11.5, DIM, anchor="middle"),
        text(ca, 80, "Alice", 15, weight=600, anchor="middle"),
        text(cb, 80, "Bob", 15, weight=600, anchor="middle"),
        arrow(f"M{ca} {r1 + H / 2}V{r2 - H / 2}"), arrow(f"M{ca} {r2 + H / 2}V{r3 - H / 2}"),
        arrow(f"M{cb} {r1 + H / 2}V{r2 - H / 2}"), arrow(f"M{cb} {r2 + H / 2}V{r3 - H / 2}"),
        arrow(f"M{ca + W / 2} {r2}L{cb - W / 2} {r3}"), arrow(f"M{cb - W / 2} {r2}L{ca + W / 2} {r3}"),
        text(272, r2 - 4, "A goes to Bob", 11.5, DIM),
        text(488, r2 - 4, "B goes to Alice", 11.5, DIM, anchor="end"),
        box(ca, r1, "Pick secret a"), box(ca, r2, "Publish A = aG"), box(ca, r3, "Compute aB = abG", True),
        box(cb, r1, "Pick secret b"), box(cb, r2, "Publish B = bG"), box(cb, r3, "Compute bA = abG", True),
    ]
    return figure(svg(760, 376, "ECDH message flow between Alice and Bob", body),
                  "Figure 15.1. Elliptic-curve Diffie–Hellman.")


FIGS = {"chord-tangent": fig_chord_tangent, "points": fig_points, "ring": fig_ring, "ecdh": fig_ecdh}
