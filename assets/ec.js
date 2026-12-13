/* ============================================================
   ec.js — elliptic-curve arithmetic for this book's calculators
   Short Weierstrass curves  y^2 = x^3 + a x + b  over F_p, using BigInt.
   Mirrors code/ec.py. For learning only: not constant-time.
   ============================================================ */
const EC = (function () {
  "use strict";

  const mod = (a, p) => ((a % p) + p) % p;

  function inv(a, p) {
    // extended Euclid
    let [r0, r1] = [mod(a, p), p], [s0, s1] = [1n, 0n];
    while (r1 !== 0n) {
      const q = r0 / r1;
      [r0, r1] = [r1, r0 - q * r1];
      [s0, s1] = [s1, s0 - q * s1];
    }
    if (r0 !== 1n) throw new Error("no inverse: " + a + " mod " + p);
    return mod(s0, p);
  }

  const INF = null; // point at infinity, O

  function curve(a, b, p) {
    a = BigInt(a); b = BigInt(b); p = BigInt(p);
    if (p < 3n) throw new Error("p must be an odd prime");
    if (mod(4n * a ** 3n + 27n * b ** 2n, p) === 0n) throw new Error("singular curve: 4a³ + 27b² ≡ 0 (mod p)");
    return { a, b, p };
  }

  function contains(C, P) {
    if (P === INF) return true;
    const [x, y] = P;
    return mod(y * y - (x ** 3n + C.a * x + C.b), C.p) === 0n;
  }

  const neg = (C, P) => (P === INF ? INF : [P[0], mod(-P[1], C.p)]);

  // returns { R, lam } where lam is the slope used (or null)
  function addStep(C, P, Q) {
    if (P === INF) return { R: Q, lam: null };
    if (Q === INF) return { R: P, lam: null };
    const [x1, y1] = P, [x2, y2] = Q, p = C.p;
    if (x1 === x2 && mod(y1 + y2, p) === 0n) return { R: INF, lam: null };
    const lam = (x1 === x2 && y1 === y2)
      ? mod((3n * x1 * x1 + C.a) * inv(2n * y1, p), p)
      : mod((y2 - y1) * inv(x2 - x1, p), p);
    const x3 = mod(lam * lam - x1 - x2, p);
    const y3 = mod(lam * (x1 - x3) - y1, p);
    return { R: [x3, y3], lam };
  }

  const add = (C, P, Q) => addStep(C, P, Q).R;

  // double-and-add; trace = optional array that collects one line per bit
  function mul(C, k, P, trace) {
    k = BigInt(k);
    if (k < 0n) return mul(C, -k, neg(C, P), trace);
    let R = INF;
    for (const bit of k.toString(2)) {
      R = add(C, R, R);
      let line = `bit ${bit}: double → ${fmt(R)}`;
      if (bit === "1") { R = add(C, R, P); line += `, add → ${fmt(R)}`; }
      if (trace) trace.push(line);
    }
    return R;
  }

  function points(C) {
    if (C.p > 5000n) throw new Error("listing points is limited to p ≤ 5000");
    const p = Number(C.p), sq = new Map();
    for (let y = 0; y < p; y++) {
      const s = (y * y) % p;
      if (!sq.has(s)) sq.set(s, []);
      sq.get(s).push(y);
    }
    const out = [];
    for (let x = 0; x < p; x++) {
      const rhs = Number(mod(BigInt(x) ** 3n + C.a * BigInt(x) + C.b, C.p));
      for (const y of sq.get(rhs) || []) out.push([BigInt(x), BigInt(y)]);
    }
    return out;
  }

  function order(C, P) {
    let k = 1n, R = P;
    while (R !== INF) { R = add(C, R, P); k++; if (k > 100000n) throw new Error("order too large to walk"); }
    return k;
  }

  const fmt = P => (P === INF ? "O" : `(${P[0]}, ${P[1]})`);

  // "5, 1" or "(5,1)" → [5n, 1n]; "O" → INF
  function parsePoint(s) {
    const t = String(s).trim();
    if (/^o$/i.test(t)) return INF;
    const m = t.replace(/[()\s]/g, "").split(",");
    if (m.length !== 2 || m.some(v => !/^-?(0x[0-9a-f]+|\d+)$/i.test(v))) throw new Error("write a point as x, y");
    return [BigInt(m[0]), BigInt(m[1])];
  }

  const parseInt_ = s => {
    const t = String(s).trim();
    if (!/^-?(0x[0-9a-f]+|\d+)$/i.test(t)) throw new Error("not an integer: " + (t || "(empty)"));
    return t.startsWith("-") ? -BigInt(t.slice(1)) : BigInt(t);
  };

  // ---- ECDSA (z is the already-hashed message, as an integer) ----
  function sign(C, G, n, d, z, k) {
    const R = mul(C, k, G);
    const r = mod(R[0], n);
    if (r === 0n) throw new Error("r = 0: pick another k");
    const s = mod(inv(k, n) * (z + r * d), n);
    if (s === 0n) throw new Error("s = 0: pick another k");
    return { r, s, R };
  }

  function verify(C, G, n, Q, z, r, s) {
    if (r < 1n || r >= n || s < 1n || s >= n) return { ok: false };
    const w = inv(s, n), u1 = mod(z * w, n), u2 = mod(r * w, n);
    const X = add(C, mul(C, u1, G), mul(C, u2, Q));
    return { ok: X !== INF && mod(X[0], n) === r, w, u1, u2, X };
  }

  // ---- curves used in the book ----
  const TOY = { C: curve(2, 2, 17), G: [5n, 1n], n: 19n };
  const SECP256K1 = {
    C: curve(0, 7, 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2Fn),
    G: [0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798n,
        0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8n],
    n: 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141n
  };

  const hex = (v, bytes) => v.toString(16).padStart(bytes * 2, "0");

  return { mod, inv, INF, curve, contains, neg, add, addStep, mul, points, order,
           fmt, parsePoint, parseInt: parseInt_, sign, verify, TOY, SECP256K1, hex };
})();
