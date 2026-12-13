/* calc-part3.js — live calculators for Part III, public-key basics (BigInt). */
(function () {
  "use strict";
  const { lines, big, modn, gcd, powmod, inv } = BookCalc;

  // Miller–Rabin with fixed bases: deterministic below 3.3 × 10^24
  function isPrime(n) {
    if (n < 2n) return false;
    for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n]) {
      if (n % p === 0n) return n === p;
    }
    let d = n - 1n, s = 0;
    while (d % 2n === 0n) { d /= 2n; s++; }
    for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n]) {
      let x = powmod(a, d, n);
      if (x === 1n || x === n - 1n) continue;
      let ok = false;
      for (let i = 1; i < s; i++) { x = x * x % n; if (x === n - 1n) { ok = true; break; } }
      if (!ok) return false;
    }
    return true;
  }

  function rho(n, budget) {
    if (n % 2n === 0n) return 2n;
    for (let c = 1n; c < 20n; c++) {
      let x = 2n, y = 2n, d = 1n, steps = 0;
      while (d === 1n) {
        x = (x * x + c) % n; y = (y * y + c) % n; y = (y * y + c) % n;
        d = gcd(x - y, n);
        if (++steps > budget) throw new Error(`gave up after ${budget.toLocaleString()} steps: the smaller factor is too big for a browser demo`);
      }
      if (d !== n) return d;
    }
    throw new Error("no factor found");
  }

  BookCalc.register({
    "09-diffie-hellman.md": [
      ["calc-dh", {
        title: "Diffie–Hellman mod p",
        fields: [
          { id: "p", label: "prime p", value: "23" },
          { id: "g", label: "generator g", value: "5" },
          { id: "a", label: "Alice's a", value: "6" },
          { id: "b", label: "Bob's b", value: "15" }
        ],
        output: { label: "exchange", sub: "public, then shared" },
        compute({ p, g, a, b }) {
          p = big(p, "p"); g = big(g, "g"); a = big(a, "a"); b = big(b, "b");
          if (!isPrime(p)) throw new Error("p must be prime");
          if (a < 1n || b < 1n) throw new Error("secrets must be positive");
          const A = powmod(g, a, p), B = powmod(g, b, p);
          return lines(`A = g^a mod p = ${A}`, `B = g^b mod p = ${B}`,
            `Alice: B^a mod p = ${powmod(B, a, p)}`, `Bob:   A^b mod p = ${powmod(A, b, p)}`);
        }
      }]
    ],

    "10-rsa.md": [
      ["calc-rsa", {
        title: "Toy RSA",
        fields: [
          { id: "p", label: "prime p", value: "61" },
          { id: "q", label: "prime q", value: "53" },
          { id: "e", label: "public e", value: "17" },
          { id: "m", label: "message m", value: "65" }
        ],
        output: { label: "keys and result", sub: "textbook RSA" },
        compute({ p, q, e, m }) {
          p = big(p, "p"); q = big(q, "q"); e = big(e, "e"); m = big(m, "m");
          if (!isPrime(p) || !isPrime(q)) throw new Error("p and q must both be prime");
          if (p === q) throw new Error("p and q must be different");
          const n = p * q, phi = (p - 1n) * (q - 1n);
          if (gcd(e, phi) !== 1n) throw new Error(`gcd(e, φ) = ${gcd(e, phi)}: pick another e`);
          if (m < 0n || m >= n) throw new Error(`the message must be a number from 0 to n − 1 = ${n - 1n}`);
          const d = inv(e, phi), c = powmod(m, e, n);
          return lines(`n = ${n}`, `φ(n) = ${phi}`, `d = ${d}`, `c = m^e mod n = ${c}`, `c^d mod n = ${powmod(c, d, n)}`);
        }
      }]
    ],

    "11-attacks-on-discrete-log-and-factoring.md": [
      ["calc-rho", {
        title: "Pollard's rho factoring",
        fields: [
          { id: "n", label: "n", value: "10403" }
        ],
        output: { label: "factors", sub: "x → x² + c mod n" },
        compute({ n }) {
          n = big(n, "n");
          if (n < 4n) throw new Error("enter a composite number of at least 4");
          if (isPrime(n)) return `${n} is prime`;
          const t0 = performance.now();
          const out = [], stack = [n];
          while (stack.length) {
            const x = stack.pop();
            if (isPrime(x)) { out.push(x); continue; }
            const f = rho(x, 3000000);
            stack.push(f, x / f);
          }
          out.sort((a, b) => (a < b ? -1 : 1));
          return lines(`${n} = ${out.join(" × ")}`, `${(performance.now() - t0).toFixed(1)} ms`);
        }
      }]
    ]
  });
})();
