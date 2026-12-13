/* calc-part6.js — live calculators for Part VI: zero knowledge, lattices, sharing (BigInt). */
(function () {
  "use strict";
  const { lines, big, modn, powmod, inv } = BookCalc;

  const randBelow = n => {               // uniform BigInt in [0, n)
    const bytes = Math.ceil(n.toString(16).length / 2) + 8;
    const b = crypto.getRandomValues(new Uint8Array(bytes));
    return modn(BigInt("0x" + [...b].map(x => x.toString(16).padStart(2, "0")).join("")), n);
  };
  const randInt = (lo, hi) => lo + Math.floor(Math.random() * (hi - lo + 1));   // fine for a noise demo

  function lagrangeAt0(shares, p) {
    let secret = 0n;
    shares.forEach(([xi, yi], i) => {
      let num = 1n, den = 1n;
      shares.forEach(([xj], j) => { if (i !== j) { num = modn(num * -xj, p); den = modn(den * (xi - xj), p); } });
      secret = modn(secret + yi * num * inv(den, p), p);
    });
    return secret;
  }

  BookCalc.register({
    "22-zero-knowledge-proofs.md": [
      ["calc-schnorr", {
        title: "Schnorr's protocol",
        fields: [
          { id: "p", label: "prime p", value: "23" },
          { id: "q", label: "order q of g", value: "11" },
          { id: "g", label: "generator g", value: "4" },
          { id: "y", label: "public y", value: "18" },
          { id: "x", label: "prover's x", value: "3" },
          { id: "r", label: "nonce r", value: "5" },
          { id: "c", label: "challenge c", value: "7" }
        ],
        output: { label: "transcript", sub: "commit, challenge, response" },
        compute(v) {
          const p = big(v.p, "p"), q = big(v.q, "q"), g = big(v.g, "g"), y = big(v.y, "y");
          const x = big(v.x, "x"), r = big(v.r, "r"), c = big(v.c, "c");
          if (powmod(g, q, p) !== 1n) throw new Error(`g^q mod p = ${powmod(g, q, p)}, not 1: q is not the order of g`);
          const t = powmod(g, r, p), s = modn(r + c * x, q);
          const left = powmod(g, s, p), right = modn(t * powmod(y, c, p), p);
          return lines(`t = g^r mod p = ${t}`, `s = r + c·x mod q = ${s}`,
            `g^s mod p = ${left}`, `t·y^c mod p = ${right}`,
            left === right ? "✓ accept" : `✗ reject${powmod(g, x, p) !== y ? ` (g^x = ${powmod(g, x, p)}, not y)` : ""}`);
        }
      }]
    ],

    "23-post-quantum-cryptography.md": [
      ["calc-lwe", {
        title: "Toy LWE: noise versus errors",
        fields: [
          { id: "q", label: "modulus q", type: "number", value: "3329", min: "17" },
          { id: "n", label: "secret length n", type: "number", value: "16", min: "1", max: "256" },
          { id: "m", label: "equations m", type: "number", value: "40", min: "1", max: "400" },
          { id: "B", label: "noise bound B", type: "number", value: "2", min: "0" },
          { id: "trials", label: "bits to try", type: "number", value: "500", min: "1", max: "5000" }
        ],
        output: { label: "result", sub: "Regev encryption" },
        compute({ q, n, m, B, trials }) {
          [q, n, m, B, trials] = [q, n, m, B, trials].map(Math.floor);
          if (!(q >= 17 && n >= 1 && n <= 256 && m >= 1 && m <= 400 && B >= 0 && trials >= 1 && trials <= 5000)) throw new Error("check the ranges: n ≤ 256, m ≤ 400, trials ≤ 5000");
          const md = a => ((a % q) + q) % q;
          const s = Array.from({ length: n }, () => randInt(-2, 2));
          const A = Array.from({ length: m }, () => Array.from({ length: n }, () => randInt(0, q - 1)));
          const b = A.map(row => md(row.reduce((acc, a, j) => acc + a * s[j], 0) + randInt(-B, B)));
          let errors = 0, worst = 0;
          for (let k = 0; k < trials; k++) {
            const bit = k & 1, u = new Array(n).fill(0);
            let v = bit * Math.floor(q / 2);
            for (let i = 0; i < m; i++) if (Math.random() < 0.5) { for (let j = 0; j < n; j++) u[j] += A[i][j]; v += b[i]; }
            const d = md(v - u.reduce((acc, a, j) => acc + md(a) * s[j], 0));
            const noise = md(d - bit * Math.floor(q / 2)); worst = Math.max(worst, Math.min(noise, q - noise));
            if ((d > q / 4 && d < 3 * q / 4 ? 1 : 0) !== bit) errors++;
          }
          return lines(`decryption errors: ${errors} of ${trials}`, `largest noise seen: ${worst} (safe below q/4 ≈ ${Math.floor(q / 4)})`,
            errors ? "too noisy: real schemes bound the noise so this never happens" : "all correct");
        }
      }]
    ],

    "24-threshold-and-multi-party.md": [
      ["calc-shamir", {
        title: "Shamir: split",
        fields: [
          { id: "s", label: "secret", value: "42" },
          { id: "t", label: "threshold t", type: "number", value: "3", min: "1" },
          { id: "n", label: "shares n", type: "number", value: "5", min: "1", max: "50" },
          { id: "p", label: "prime p", value: "2147483647" }
        ],
        output: { label: "shares", sub: "random polynomial, new on each change" },
        compute(v) {
          const s = big(v.s, "secret"), p = big(v.p, "p"), t = Math.floor(v.t), n = Math.floor(v.n);
          if (!(t >= 1 && n >= t && n <= 50)) throw new Error("need 1 ≤ t ≤ n ≤ 50");
          if (s < 0n || s >= p) throw new Error("the secret must be from 0 to p − 1");
          const a = [s, ...Array.from({ length: t - 1 }, () => randBelow(p))];
          const f = x => a.reduceRight((acc, c) => modn(acc * x + c, p), 0n);
          const shares = Array.from({ length: n }, (_, i) => `${i + 1}:${f(BigInt(i + 1))}`);
          return lines(`f(x) = ${a.map((c, i) => i ? `${c}·x${i > 1 ? "^" + i : ""}` : `${c}`).join(" + ")}  (mod p)`, shares.join("  "));
        }
      }],
      ["calc-combine", {
        title: "Shamir: combine",
        fields: [
          { id: "sh", label: "shares x:y", value: "1:58 3:23 4:69" },
          { id: "p", label: "prime p", value: "97" }
        ],
        output: { label: "f(0)", sub: "Lagrange interpolation" },
        compute(v) {
          const p = big(v.p, "p");
          const shares = v.sh.trim().split(/[\s,]+/).filter(Boolean).map(tok => {
            const m = tok.match(/^(\d+):(\d+)$/);
            if (!m) throw new Error(`"${tok}" is not x:y`);
            return [BigInt(m[1]), BigInt(m[2])];
          });
          if (!shares.length) throw new Error("enter at least one share");
          if (new Set(shares.map(s => s[0].toString())).size !== shares.length) throw new Error("each x must be different");
          return lines(`secret = ${lagrangeAt0(shares, p)}`, `from ${shares.length} share${shares.length > 1 ? "s" : ""}`);
        }
      }]
    ]
  });
})();
