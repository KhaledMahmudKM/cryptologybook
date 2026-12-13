/* calc-part5.js — live calculators for Part V, protocols in practice.
   PBKDF2, HMAC and SHA-256 run on the browser's own Web Crypto API. */
(function () {
  "use strict";
  const { lines, hex, unhex, modn } = BookCalc;
  const enc = new TextEncoder();
  const subtle = crypto.subtle;

  async function hmac(keyBytes, msg) {
    const k = await subtle.importKey("raw", keyBytes.length ? keyBytes : new Uint8Array(32),
      { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
    return new Uint8Array(await subtle.sign("HMAC", k, msg));
  }
  const cat = (...xs) => { const out = new Uint8Array(xs.reduce((a, x) => a + x.length, 0)); let i = 0; for (const x of xs) { out.set(x, i); i += x.length; } return out; };

  async function hkdfExpand(prk, info, len) {
    let out = new Uint8Array(0), t = new Uint8Array(0);
    for (let i = 1; out.length < len; i++) { t = await hmac(prk, cat(t, info, Uint8Array.of(i))); out = cat(out, t); }
    return out.slice(0, len);
  }
  const sha256 = async b => new Uint8Array(await subtle.digest("SHA-256", b));
  const chunks = (h, n = 64) => h.match(new RegExp(`.{1,${n}}`, "g")) || [];

  // ---- toy certificate chain, signed with ECDSA on secp256k1 (ec.js) ----
  const K = EC.SECP256K1;
  const randScalar = () => { const b = crypto.getRandomValues(new Uint8Array(40)); return modn(BigInt("0x" + hex(b)), K.n - 1n) + 1n; };
  const canon = o => JSON.stringify(Object.keys(o).sort().reduce((a, k) => (a[k] = o[k], a), {}));
  const tbs = c => { const { signature, ...rest } = c; return enc.encode(canon(rest)); };
  const zOf = async c => modn(BigInt("0x" + hex(await sha256(tbs(c)))), K.n);
  const keypair = () => { const d = randScalar(); return { d, Q: EC.mul(K.C, d, K.G) }; };
  async function issue(subject, Q, issuer, d, nb, na, isCa, names, serial) {
    const c = { serial, subject, issuer, public_key: [Q[0].toString(16), Q[1].toString(16)], not_before: nb, not_after: na, is_ca: isCa, names };
    const { r, s } = EC.sign(K.C, K.G, K.n, d, await zOf(c), randScalar());
    c.signature = [r.toString(16), s.toString(16)];
    return c;
  }
  let demo = null;
  function demoPki() {
    if (!demo) demo = (async () => {
      const root = keypair(), inter = keypair(), leaf = keypair();
      return {
        root: await issue("Toy Root CA", root.Q, "Toy Root CA", root.d, "2024-01-01", "2044-01-01", true, [], 1),
        inter: await issue("Toy Issuing CA", inter.Q, "Toy Root CA", root.d, "2025-01-01", "2030-01-01", true, [], 2),
        leaf: await issue("shop.example", leaf.Q, "Toy Issuing CA", inter.d, "2026-09-01", "2026-12-30", false, ["shop.example", "www.shop.example"], 3)
      };
    })();
    return demo;
  }
  async function validate(chain, roots, today, host, revoked, log) {
    const leaf = chain[0];
    log(`leaf names: ${leaf.names.join(", ")}`);
    if (!leaf.names.includes(host)) return `✗ name mismatch: ${host} is not in the certificate`;
    for (let i = 0; i < chain.length; i++) {
      const c = chain[i];
      if (!(c.not_before <= today && today <= c.not_after)) return `✗ ${c.subject}: valid ${c.not_before} to ${c.not_after}, not on ${today}`;
      if (revoked.includes(c.serial)) return `✗ ${c.subject}: serial ${c.serial} is revoked`;
      if (i > 0 && !c.is_ca) return `✗ ${c.subject}: not allowed to issue certificates`;
      const iss = chain[i + 1] || roots.find(r => r.subject === c.issuer);
      if (!iss) return `✗ ${c.issuer}: not a trusted root`;
      const Q = [BigInt("0x" + iss.public_key[0]), BigInt("0x" + iss.public_key[1])];
      const ok = EC.verify(K.C, K.G, K.n, Q, await zOf(c), BigInt("0x" + c.signature[0]), BigInt("0x" + c.signature[1])).ok;
      log(`${c.subject} ← signed by ${iss.subject}: signature ${ok ? "verifies" : "FAILS"}`);
      if (!ok) return `✗ ${c.subject}: bad signature`;
    }
    return "✓ valid chain";
  }

  BookCalc.register({
    "18-key-derivation-and-password-hashing.md": [
      ["calc-pbkdf2", {
        title: "PBKDF2-HMAC-SHA256 (Web Crypto)",
        fields: [
          { id: "pw", label: "password", value: "password" },
          { id: "salt", label: "salt", value: "salt" },
          { id: "it", label: "iterations", type: "number", value: "1", min: "1" }
        ],
        output: { label: "derived key", sub: "32 bytes" },
        async compute({ pw, salt, it }) {
          if (!(it >= 1) || it > 1e8) throw new Error("iterations from 1 to 100,000,000");
          const base = await subtle.importKey("raw", enc.encode(pw), "PBKDF2", false, ["deriveBits"]);
          const t = performance.now();
          const bits = new Uint8Array(await subtle.deriveBits({ name: "PBKDF2", hash: "SHA-256", salt: enc.encode(salt), iterations: Math.floor(it) }, base, 256));
          const ms = performance.now() - t;
          return lines(hex(bits), `${ms.toFixed(1)} ms here; an attacker pays this for every guess`);
        }
      }],
      ["calc-hkdf", {
        title: "HKDF-SHA256 (Web Crypto)",
        fields: [
          { id: "ikm", label: "IKM (hex)", value: "0b".repeat(22) },
          { id: "salt", label: "salt (hex)", value: "000102030405060708090a0b0c" },
          { id: "info", label: "info (hex)", value: "f0f1f2f3f4f5f6f7f8f9" },
          { id: "len", label: "length (bytes)", type: "number", value: "42", min: "1", max: "255" }
        ],
        output: { label: "PRK and OKM", sub: "RFC 5869" },
        async compute({ ikm, salt, info, len }) {
          if (!(len >= 1 && len <= 255 * 32)) throw new Error("length from 1 to 8160 bytes");
          const prk = await hmac(unhex(salt), unhex(ikm));
          const okm = await hkdfExpand(prk, unhex(info), Math.floor(len));
          return lines(`PRK = ${hex(prk)}`, "OKM =", chunks(hex(okm)));
        }
      }]
    ],

    "19-certificates-and-pki.md": [
      ["calc-chain", {
        title: "Validate a toy certificate chain",
        fields: [
          { id: "host", label: "hostname", value: "shop.example" },
          { id: "today", label: "date (YYYY-MM-DD)", value: "2026-12-05" },
          { id: "rev", label: "revoked serials", value: "", placeholder: "e.g. 3 or 2,3" },
          { id: "tamper", label: "tamper with leaf key?", value: "no", placeholder: "yes or no" }
        ],
        output: { label: "checks", sub: "leaf → intermediate → root" },
        async compute({ host, today, rev, tamper }) {
          if (!/^\d{4}-\d{2}-\d{2}$/.test(today.trim())) throw new Error("date as YYYY-MM-DD");
          const revoked = rev.split(/[\s,]+/).filter(Boolean).map(Number);
          const p = await demoPki();
          const leaf = JSON.parse(JSON.stringify(p.leaf));
          if (/^y/i.test(tamper.trim())) {
            const eve = keypair();
            leaf.public_key = [eve.Q[0].toString(16), eve.Q[1].toString(16)];
          }
          const log = [];
          const verdict = await validate([leaf, p.inter], [p.root], today.trim(), host.trim(), revoked, m => log.push(m));
          return lines(log, verdict);
        }
      }]
    ],

    "20-tls-1-3.md": [
      ["calc-tls", {
        title: "HKDF-Expand-Label (TLS 1.3)",
        fields: [
          { id: "secret", label: "secret (hex)", value: "33ad0a1c607ec03b09e6cd9893680ce210adf300aa1f2660e1b22e10f170f92a" },
          { id: "label", label: "label", value: "derived" },
          { id: "ctx", label: "context (hex)", value: "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", placeholder: "transcript hash; this default is SHA-256 of nothing" },
          { id: "len", label: "length", type: "number", value: "32", min: "1", max: "255" }
        ],
        output: { label: "output", sub: "RFC 8446 §7.1" },
        async compute({ secret, label, ctx, len }) {
          const full = enc.encode("tls13 " + label), c = unhex(ctx), n = Math.floor(len);
          if (!(n >= 1 && n <= 255)) throw new Error("length from 1 to 255");
          if (full.length > 255 || c.length > 255) throw new Error("label or context too long");
          const info = cat(Uint8Array.of(n >> 8, n & 255, full.length), full, Uint8Array.of(c.length), c);
          const out = await hkdfExpand(unhex(secret), info, n);
          return lines(`info = ${hex(info)}`, `out  = ${hex(out)}`);
        }
      }]
    ],

    "21-randomness-and-side-channels.md": [
      ["calc-leak", {
        title: "Early-exit comparison",
        fields: [
          { id: "secret", label: "secret tag", value: "8c1f" },
          { id: "guess", label: "guess", value: "8c00" }
        ],
        output: { label: "what the timing reveals", sub: "one step per character" },
        compute({ secret, guess }) {
          let steps = 0, eq = true;
          for (let i = 0; i < Math.min(secret.length, guess.length); i++) {
            steps++;
            if (secret[i] !== guess[i]) { eq = false; break; }
          }
          if (eq && secret.length !== guess.length) eq = false;
          const known = eq ? secret.length : steps - 1;
          return lines(`${steps} character${steps === 1 ? "" : "s"} compared → ${eq ? "match" : "no match"}`,
            `the attacker now knows the first ${known} character${known === 1 ? "" : "s"}: "${guess.slice(0, known)}"`,
            "hmac.compare_digest always checks every character instead");
        }
      }]
    ]
  });
})();
