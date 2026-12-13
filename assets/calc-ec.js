/* calc-ec.js — live calculators for Part IV, elliptic curves (maths in ec.js). */
(function () {
  "use strict";
  const { I, lines } = BookCalc;
  const toyCurve = () => EC.TOY;

  BookCalc.register({
    // ---------- Elliptic curves: geometry over the reals ----------
    "12-elliptic-curves-and-point-addition.md": [
      ["ec1", {
        title: "Point addition over the real numbers",
        fields: [
          { id: "a", label: "a", value: "-1" },
          { id: "b", label: "b", value: "1" },
          { id: "x1", label: "x of P", value: "-1" },
          { id: "x2", label: "x of Q", value: "0" }
        ],
        output: { label: "P + Q", sub: "chord or tangent" },
        compute({ a, b, x1, x2 }) {
          [a, b, x1, x2] = [a, b, x1, x2].map(Number);
          if ([a, b, x1, x2].some(Number.isNaN)) throw new Error("enter numbers");
          const f = x => x ** 3 + a * x + b;
          if (f(x1) < 0 || f(x2) < 0) throw new Error("no real point at that x (x³ + ax + b < 0)");
          const y1 = Math.sqrt(f(x1)), y2 = Math.sqrt(f(x2));
          const r = v => +v.toFixed(4);
          let lam;
          if (x1 === x2) {
            if (y1 === 0) return "P is on the x-axis: its tangent is vertical, so 2P = O";
            lam = (3 * x1 * x1 + a) / (2 * y1);
          } else lam = (y2 - y1) / (x2 - x1);
          const x3 = lam * lam - x1 - x2, y3 = lam * (x1 - x3) - y1;
          return lines(
            `P = (${r(x1)}, ${r(y1)})   Q = (${r(x2)}, ${r(y2)})   (upper points)`,
            `${x1 === x2 ? "tangent" : "chord"} slope λ = ${r(lam)}`,
            `third point = (${r(x3)}, ${r(-y3)})`,
            `P + Q = (${r(x3)}, ${r(y3)})`);
        }
      }]
    ],

    // ---------- Elliptic curves over F_p ----------
    "13-curves-over-finite-fields.md": [
      ["ec2a", {
        title: "List every point of a curve mod p",
        fields: [
          { id: "a", label: "a", value: "2" },
          { id: "b", label: "b", value: "2" },
          { id: "p", label: "prime p", value: "17" }
        ],
        output: { label: "points", sub: "plus O" },
        compute({ a, b, p }) {
          const C = EC.curve(I(a), I(b), I(p));
          const pts = EC.points(C);
          const pn = Number(C.p), bound = 2 * Math.sqrt(pn);
          return lines(
            `${pts.length} affine points + O = ${pts.length + 1} points`,
            `Hasse: between ${Math.ceil(pn + 1 - bound)} and ${Math.floor(pn + 1 + bound)}`,
            pts.slice(0, 400).map(EC.fmt).join("  ") + (pts.length > 400 ? "  …" : ""));
        }
      }],
      ["ec2b", {
        title: "Add two points mod p",
        fields: [
          { id: "a", label: "a", value: "2" },
          { id: "b", label: "b", value: "2" },
          { id: "p", label: "prime p", value: "17" },
          { id: "P", label: "P", value: "5, 1" },
          { id: "Q", label: "Q", value: "6, 3" }
        ],
        output: { label: "P + Q", sub: "mod p" },
        compute({ a, b, p, P, Q }) {
          const C = EC.curve(I(a), I(b), I(p));
          P = EC.parsePoint(P); Q = EC.parsePoint(Q);
          for (const [name, X] of [["P", P], ["Q", Q]])
            if (!EC.contains(C, X)) throw new Error(`${name} = ${EC.fmt(X)} is not on the curve`);
          const { R, lam } = EC.addStep(C, P, Q);
          return lines(lam === null ? "no slope needed" : `slope λ = ${lam}`, `P + Q = ${EC.fmt(R)}`);
        }
      }]
    ],

    // ---------- Scalar multiplication ----------
    "14-scalar-multiplication.md": [
      ["ec3", {
        title: "Scalar multiplication by double-and-add",
        fields: [
          { id: "a", label: "a", value: "2" },
          { id: "b", label: "b", value: "2" },
          { id: "p", label: "prime p", value: "17" },
          { id: "G", label: "point G", value: "5, 1" },
          { id: "k", label: "k", value: "13" }
        ],
        output: { label: "kG", sub: "with trace" },
        compute({ a, b, p, G, k }) {
          const C = EC.curve(I(a), I(b), I(p));
          G = EC.parsePoint(G);
          if (!EC.contains(C, G)) throw new Error(`G = ${EC.fmt(G)} is not on the curve`);
          const kk = I(k), trace = [];
          if (kk > 2n ** 64n) throw new Error("keep k below 2^64 here");
          const R = EC.mul(C, kk, G, trace);
          return lines(`k = ${kk} = ${kk.toString(2)} in binary`, trace, `kG = ${EC.fmt(R)}`);
        }
      }]
    ],

    // ---------- ECDH ----------
    "15-ecdh.md": [
      ["ec4", {
        title: "ECDH on the toy curve y² = x³ + 2x + 2 mod 17",
        fields: [
          { id: "sa", label: "Alice's a", value: "3" },
          { id: "sb", label: "Bob's b", value: "7" }
        ],
        output: { label: "shared", sub: "G = (5, 1), n = 19" },
        compute({ sa, sb }) {
          const { C, G, n } = toyCurve();
          const a = I(sa), b = I(sb);
          if (a < 1n || a >= n || b < 1n || b >= n) throw new Error("secrets run from 1 to 18");
          const A = EC.mul(C, a, G), B = EC.mul(C, b, G);
          return lines(
            `A = aG = ${EC.fmt(A)}   B = bG = ${EC.fmt(B)}`,
            `Alice: aB = ${EC.fmt(EC.mul(C, a, B))}`,
            `Bob:   bA = ${EC.fmt(EC.mul(C, b, A))}`,
            `ab mod n = ${(a * b) % n}`);
        }
      }]
    ],

    // ---------- ECDSA ----------
    "16-ecdsa.md": [
      ["ec5", {
        title: "ECDSA sign and verify on the toy curve",
        fields: [
          { id: "d", label: "private d", value: "7" },
          { id: "z", label: "hash z", value: "10" },
          { id: "k", label: "nonce k", value: "3" },
          { id: "zv", label: "verify z", value: "10" }
        ],
        output: { label: "signature", sub: "mod n = 19" },
        compute({ d, z, k, zv }) {
          const { C, G, n } = toyCurve();
          d = I(d); z = I(z); k = I(k); zv = I(zv);
          if (d < 1n || d >= n || k < 1n || k >= n) throw new Error("d and k run from 1 to 18");
          const Q = EC.mul(C, d, G);
          const { r, s, R } = EC.sign(C, G, n, d, EC.mod(z, n), k);
          const v = EC.verify(C, G, n, Q, EC.mod(zv, n), r, s);
          return lines(
            `public Q = dG = ${EC.fmt(Q)}`,
            `R = kG = ${EC.fmt(R)}  →  r = ${r}`,
            `s = k⁻¹(z + r·d) mod 19 = ${s}`,
            `signature (r, s) = (${r}, ${s})`,
            `verify with z = ${zv}: w = ${v.w}, u₁ = ${v.u1}, u₂ = ${v.u2}, X = ${EC.fmt(v.X)}`,
            v.ok ? "✓ valid: x(X) = r" : "✗ invalid: x(X) ≠ r");
        }
      }]
    ],

    // ---------- Real curves ----------
    "17-real-world-curves.md": [
      ["ec6", {
        title: "secp256k1: private key → public key",
        fields: [
          { id: "d", label: "private key", value: "1", placeholder: "decimal or 0x hex" }
        ],
        output: { label: "public key", sub: "Q = dG" },
        compute({ d }) {
          const { C, G, n } = EC.SECP256K1;
          d = I(d);
          if (d < 1n || d >= n) throw new Error("the private key must be in 1 … n − 1");
          const Q = EC.mul(C, d, G);
          const prefix = Q[1] % 2n === 0n ? "02" : "03";
          return lines(
            `x = ${EC.hex(Q[0], 32)}`,
            `y = ${EC.hex(Q[1], 32)}`,
            `compressed = ${prefix}${EC.hex(Q[0], 32)}`);
        }
      }]
    ]
  });
})();
