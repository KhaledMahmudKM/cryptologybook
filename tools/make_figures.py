"""make_figures.py — redraws every inline SVG figure in the chapters.

A chapter marks a figure with
    <!-- fig:NAME -->  ...  <!-- /fig -->
and this script replaces what sits between the markers with the drawing
that a tools/figs_*.py module registers under NAME. Run:
    python3 tools/make_figures.py
"""
import importlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
CH = HERE.parent / "chapters"

FIGS = {}
for mod in sorted(HERE.glob("figs_*.py")):
    for name, fn in importlib.import_module(mod.stem).FIGS.items():
        if name in FIGS:
            raise SystemExit(f"duplicate figure name {name} in {mod.name}")
        FIGS[name] = fn

if __name__ == "__main__":
    pat = re.compile(r"<!-- fig:([\w-]+) -->.*?<!-- /fig -->", re.S)
    missing = set()
    for md in sorted(CH.glob("*.md")):
        src = md.read_text()

        def draw(m):
            name = m.group(1)
            if name not in FIGS:
                missing.add(name)
                return m.group(0)
            return f"<!-- fig:{name} -->\n{FIGS[name]()}\n<!-- /fig -->"

        new = pat.sub(draw, src)
        if new != src:
            md.write_text(new)
            print("updated", md.name)
    if missing:
        raise SystemExit("no drawing for: " + ", ".join(sorted(missing)))
