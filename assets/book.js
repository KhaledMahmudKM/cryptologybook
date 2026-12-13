/* ============================================================
   book.js — chapter wiring for the cryptology book.
   Each chapter's markdown contains an empty <div id="..."></div>;
   the engine calls these hooks after rendering that chapter.
   Calculators are declared per part in calc-*.js with
       BookCalc.register({ "chapter.md": [[divId, config], ...] })
   and mounted with the hash book's widget (hashcalc.js, mountCustom).
   ============================================================ */
const BookCalc = (function () {
  "use strict";

  const I = s => EC.parseInt(s);                       // BigInt from decimal or 0x hex
  const lines = (...xs) => xs.flat().filter(x => x !== "").join("\n");
  const big = (s, name) => { try { return I(s); } catch (e) { throw new Error(`${name}: ${e.message}`); } };
  const modn = (a, n) => ((a % n) + n) % n;
  const gcd = (a, b) => { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) [a, b] = [b, a % b]; return a; };
  const powmod = (b, e, m) => { let r = 1n; b = modn(b, m); while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; } return r; };
  const inv = (a, n) => EC.inv(a, n);
  const letters = t => t.toUpperCase().replace(/[^A-Z]/g, "");
  const hex = bytes => [...bytes].map(b => b.toString(16).padStart(2, "0")).join("");
  const unhex = s => {
    const t = s.replace(/\s+/g, "").toLowerCase();
    if (!/^([0-9a-f]{2})*$/.test(t)) throw new Error("hex must be pairs of 0-9 a-f");
    return Uint8Array.from(t.match(/../g) || [], h => parseInt(h, 16));
  };

  function register(table) {
    for (const [file, calcs] of Object.entries(table)) {
      BookEngine.onChapter(file, () => {
        for (const [id, config] of calcs) {
          HashCalc.mountCustom(id, config);
          const host = document.getElementById(id);
          if (host) host.classList.add("ec-calc"); // multi-line output (see ecfig.css)
        }
      });
    }
  }

  return { I, lines, big, modn, gcd, powmod, inv, letters, hex, unhex, register };
})();
