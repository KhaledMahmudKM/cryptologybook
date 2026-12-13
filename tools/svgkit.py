"""svgkit.py — small helpers for the book's inline SVG figures.

Colours are the book engine's CSS variables (with fallbacks), so figures
follow the light/dark theme and the reader's palette.
"""

INK = "var(--text,#1f2328)"
DIM = "var(--text-dim,#59636e)"
GRID = "var(--border,#d0d7de)"
ACC = "var(--accent,#2f7d4f)"
TINT = "var(--bg-soft,#f2f4f6)"
WARN = "#d64545"


def s(**kw):
    """inline style string from keyword args (stroke_width -> stroke-width)"""
    return ";".join(f"{k.replace('_', '-')}:{v}" for k, v in kw.items())


def text(x, y, words, size=13, fill=INK, weight=400, anchor="start", mono=False):
    fam = ";font-family:var(--mono,monospace)" if mono else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'style="{s(fill=fill, font_weight=weight)}{fam}">{words}</text>')


def rect(x, y, w, h, fill="none", stroke=None, sw=1.25, rx=8, opacity=None):
    st = {"fill": fill, "stroke": stroke or DIM, "stroke_width": sw}
    if opacity is not None:
        st["fill_opacity"] = opacity
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" style="{s(**st)}"/>'


def line(x1, y1, x2, y2, stroke=None, sw=1.25, dash=None, arrow=None):
    st = {"stroke": stroke or DIM, "stroke_width": sw, "fill": "none"}
    if dash:
        st["stroke_dasharray"] = dash
    m = f' marker-end="url(#{arrow})"' if arrow else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"{m} style="{s(**st)}"/>'


def path(d, stroke=None, sw=1.25, fill="none", arrow=None, dash=None):
    st = {"stroke": stroke or DIM, "stroke_width": sw, "fill": fill}
    if dash:
        st["stroke_dasharray"] = dash
    m = f' marker-end="url(#{arrow})"' if arrow else ""
    return f'<path d="{d}"{m} style="{s(**st)}"/>'


def marker(mid, color=None):
    return (f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
            f'markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" '
            f'style="{s(fill=color or DIM)}"/></marker></defs>')


def box(cx, cy, w, h, words, main=False, size=13, sub=None, mono=False):
    st = s(fill=ACC, fill_opacity=0.12, stroke=ACC, stroke_width=2) if main else \
        s(fill="none", stroke=DIM, stroke_width=1.25)
    out = f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w}" height="{h}" rx="8" style="{st}"/>'
    if sub:
        out += text(cx, cy - 2, words, size, weight=600 if main else 400, anchor="middle", mono=mono)
        out += text(cx, cy + 14, sub, 11.5, DIM, anchor="middle", mono=mono)
    else:
        out += text(cx, cy + size / 3, words, size, weight=600 if main else 400, anchor="middle", mono=mono)
    return out


def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{label}">' + "".join(body) + "</svg>")


def figure(svg_text, caption):
    # one line: marked keeps an HTML block together only until a blank line
    return f'<figure class="ecfig">{svg_text}<figcaption>{caption}</figcaption></figure>'


def title(t, sub=None):
    out = [text(24, 30, t, 15, weight=600)]
    if sub:
        out.append(text(24, 50, sub, 11.5, DIM))
    return out
