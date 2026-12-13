/* calc-part1.js — live calculators for Part I, Foundations. */
(function () {
  "use strict";
  const { lines, big, modn, gcd, powmod, inv, letters } = BookCalc;

  BookCalc.register({
    "01-what-cryptology-is.md": [
      ["calc-bf", {
        title: "Brute-force time",
        fields: [
          { id: "bits", label: "key bits", type: "number", min: 1, max: 1024, value: 56 },
          { id: "rate", label: "guesses / s", value: "1e12" }
        ],
        output: { label: "time", sub: "to try every key" },
        compute({ bits, rate }) {
          const r = Number(rate);
          if (!Number.isInteger(bits) || bits < 1 || bits > 1024) throw new Error("key bits: 1 – 1024");
          if (!(r > 0)) throw new Error("guesses per second must be a positive number, e.g. 1e12");
          const log10s = bits * Math.log10(2) - Math.log10(r);
          const log10y = log10s - Math.log10(3.156e7);
          const show = l => (l < 9 ? Number(10 ** l).toLocaleString("en", { maximumSignificantDigits: 3 }) : `10^${l.toFixed(1)}`);
          return lines(
            `2^${bits} keys ≈ 10^${(bits * Math.log10(2)).toFixed(1)}`,
            `${show(log10s)} seconds`,
            `${show(log10y)} years (half that on average)`,
            log10y > 10.14 ? "longer than the age of the universe" : "");
        }
      }]
    ],

    "02-classical-ciphers.md": [
      ["calc-vig", {
        title: "Caesar and Vigenère",
        fields: [
          { id: "text", label: "text", value: "attack at dawn" },
          { id: "key", label: "key", value: "LEMON" },
          { id: "mode", label: "mode", value: "encrypt", placeholder: "encrypt or decrypt" }
        ],
        output: { label: "result", sub: "A–Z only" },
        compute({ text, key, mode }) {
          const t = letters(text), k = letters(key);
          if (!t) throw new Error("enter some letters");
          if (!k) throw new Error("enter a key: one letter for Caesar, a word for Vigenère");
          const sign = /^d/i.test(mode.trim()) ? -1 : 1;
          let out = "";
          for (let i = 0; i < t.length; i++)
            out += String.fromCharCode((t.charCodeAt(i) - 65 + sign * (k.charCodeAt(i % k.length) - 65) + 26) % 26 + 65);
          return lines(out, k.length === 1 ? `Caesar, shift ${k.charCodeAt(0) - 65}` : `Vigenère, key length ${k.length}`);
        }
      }]
    ],

    "03-modular-arithmetic.md": [
      ["calc-mod", {
        title: "gcd, inverse and power mod n",
        fields: [
          { id: "a", label: "a", value: "17" },
          { id: "e", label: "exponent e", value: "13" },
          { id: "n", label: "modulus n", value: "3120" }
        ],
        output: { label: "results", sub: "any size" },
        compute({ a, e, n }) {
          a = big(a, "a"); e = big(e, "e"); n = big(n, "n");
          if (n < 2n) throw new Error("the modulus must be at least 2");
          if (e < 0n) throw new Error("use a non-negative exponent");
          const g = gcd(a, n);
          return lines(
            `a mod n = ${modn(a, n)}`,
            `gcd(a, n) = ${g}`,
            `a⁻¹ mod n = ${g === 1n ? inv(a, n) : "none, since gcd ≠ 1"}`,
            `a^e mod n = ${powmod(a, e, n)}`);
        }
      }]
    ]
  });
})();
