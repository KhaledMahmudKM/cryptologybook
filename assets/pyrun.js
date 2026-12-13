/* ============================================================
   pyrun.js — runnable, editable Python cells for this book (Pyodide)

   Every ```python code block in a chapter becomes a cell:
   the code is editable in place, "Run" executes it in the browser,
   and printed output appears under it. Cells on one page share a
   namespace, like a notebook, so a later cell can use an earlier one.

   Pyodide (CPython compiled to WebAssembly) loads from the CDN on the
   first Run only, so pages stay light until a reader asks for Python.
   The book's own modules (book.json "pyFiles", e.g. code/ec.py) are
   copied into Pyodide's file system, so `from ec import ...` works.

   A block whose first line is "# norun" stays a plain listing.
   ============================================================ */
(function () {
  "use strict";

  const PYODIDE_VERSION = "314.0.8";
  const INDEX_URL = window.PYRUN_INDEX_URL ||
    `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`;

  let pyodidePromise = null;   // shared across chapters
  let namespace = null;        // per chapter
  let currentFile = null;

  function loadScript(src) {
    return new Promise((ok, fail) => {
      const s = document.createElement("script");
      s.src = src; s.onload = ok; s.onerror = () => fail(new Error("could not load " + src));
      document.head.appendChild(s);
    });
  }

  function bookFiles() {
    const meta = (window.BookEngine && BookEngine.book) || {};
    return meta.pyFiles || [];
  }

  async function getPyodide(status) {
    if (!pyodidePromise) {
      pyodidePromise = (async () => {
        status("loading Python (first run only, a few seconds)…");
        if (typeof loadPyodide !== "function") await loadScript(INDEX_URL + "pyodide.js");
        const py = await loadPyodide({ indexURL: INDEX_URL });
        for (const path of bookFiles()) {
          const res = await fetch(path);
          if (!res.ok) throw new Error("could not fetch " + path);
          py.FS.writeFile(path.split("/").pop(), await res.text());
        }
        return py;
      })();
      pyodidePromise.catch(() => { pyodidePromise = null; });
    }
    return pyodidePromise;
  }

  function freshNamespace(py) {
    const ns = py.globals.get("dict")();
    ns.set("__name__", "__main__");
    return ns;
  }

  async function run(cell) {
    const { code, out, btn } = cell;
    const set = (text, cls) => { out.textContent = text; out.className = "py-out" + (cls ? " " + cls : ""); out.hidden = false; };
    btn.disabled = true;
    try {
      const py = await getPyodide(t => set(t, "py-status"));
      if (!namespace) namespace = freshNamespace(py);
      const src = code.innerText;
      set("running…", "py-status");
      const chunks = [];
      py.setStdout({ batched: s => chunks.push(s) });
      py.setStderr({ batched: s => chunks.push(s) });
      try {
        await py.loadPackagesFromImports(src);
        const result = await py.runPythonAsync(src, { globals: namespace });
        if (result !== undefined && result !== null && chunks.length === 0) chunks.push(String(result));
        if (result && result.destroy) result.destroy();
        set(chunks.join("\n") || "(no output)", "");
      } catch (e) {
        // keep only the useful tail of a Python traceback
        const msg = String(e.message || e).split("\n");
        const start = msg.findIndex(l => l.includes('File "<exec>"'));
        set(chunks.join("\n") + (chunks.length ? "\n" : "") + (start >= 0 ? msg.slice(start).join("\n") : msg.join("\n")), "py-err");
      }
    } catch (e) {
      set(String(e.message || e), "py-err");
    } finally {
      btn.disabled = false;
    }
  }

  function makeCell(pre) {
    const code = pre.querySelector("code");
    const original = code.innerText;
    if (/^#\s*norun\b/.test(original)) {
      code.innerHTML = code.innerHTML.replace(/^#\s*norun[^\n]*\n/, "");
      return;
    }
    const wrap = document.createElement("div");
    wrap.className = "py-cell";
    pre.parentNode.insertBefore(wrap, pre);
    wrap.appendChild(pre);

    code.setAttribute("contenteditable", "plaintext-only");
    code.setAttribute("spellcheck", "false");
    code.setAttribute("aria-label", "Python code, editable");

    const bar = document.createElement("div");
    bar.className = "py-bar";
    bar.innerHTML = `<button type="button" class="py-run">▶ Run</button>
      <button type="button" class="py-reset" title="Restore the original code">Reset</button>
      <span class="py-hint">Python · editable · runs in your browser</span>`;
    wrap.appendChild(bar);

    const out = document.createElement("pre");
    out.className = "py-out"; out.hidden = true; out.setAttribute("aria-live", "polite");
    wrap.appendChild(out);

    const cell = { code, out, btn: bar.querySelector(".py-run") };
    cell.btn.addEventListener("click", () => run(cell));
    bar.querySelector(".py-reset").addEventListener("click", () => {
      code.textContent = original;
      if (window.hljs) { delete code.dataset.highlighted; hljs.highlightElement(code); }
      out.hidden = true;
    });
    code.addEventListener("keydown", e => {
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); run(cell); }
      if (e.key === "Tab") { e.preventDefault(); document.execCommand("insertText", false, "    "); }
    });
    code.addEventListener("blur", () => {
      if (window.hljs) { const t = code.innerText; code.textContent = t; delete code.dataset.highlighted; hljs.highlightElement(code); }
    });
  }

  function setup({ file, el }) {
    if (file !== currentFile) { currentFile = file; if (namespace && namespace.destroy) namespace.destroy(); namespace = null; }
    (el || document).querySelectorAll("pre > code.language-python").forEach(c => makeCell(c.parentElement));
  }

  if (window.BookEngine) BookEngine.onChapter(setup);
  window.PyRun = { setup };
})();
