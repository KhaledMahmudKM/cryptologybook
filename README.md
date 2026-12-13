# Concise Book on Cryptology

Rendered by bookengine 1.0.8 (loaded from jsDelivr by `index.html`), same layout as the hash book.

- `book.json` sets the title, palette, `"math": true` (MathJax), the plugin styles and scripts, and
  `pyFiles`: the Python modules copied into the in-browser Python so chapter cells can import them.
- `chapters/chapters.json` lists the chapters in six parts plus an appendix (written by `tools/toc.py`);
  `chapters/home.md` is the preface. Chapters are `chapters/NN-name.md`.
- Calculators: each chapter has empty `<div id="...">` targets, filled by `assets/calc-*.js`
  (`calc-part1/2/3/5/6.js`, `calc-ec.js`) through `BookCalc.register` in `assets/book.js`, using the hash
  book's widget (`assets/hashcalc.js`, `hashcalc.css`). `assets/ec.js` is the BigInt curve arithmetic.
- Runnable Python: `assets/pyrun.js` (+ `pyrun.css`) turns every ```` ```python ```` block into an editable
  cell with Run and Reset, running in Pyodide (loaded from jsDelivr on the first Run). Cells on one page share
  variables. Start a block with `# norun` to keep it static.
- `code/*.py` are the Python companions; `python3 code/<file>.py` self-tests each one.
- Figures are inline SVG between `<!-- fig:NAME -->` and `<!-- /fig -->` markers, drawn by `tools/figs_*.py`
  (helpers in `tools/svgkit.py`). Redraw them all with `python3 tools/make_figures.py`. `assets/ecfig.css` styles them.
