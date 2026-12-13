/* calc-part2.js — live calculators for Part II, symmetric cryptography.
   AES runs on the browser's own Web Crypto API. */
(function () {
  "use strict";
  const { lines, hex, unhex } = BookCalc;
  const enc = new TextEncoder();

  const aesKey = (raw, alg) => {
    if (![16, 24, 32].includes(raw.length)) throw new Error("an AES key is 16, 24 or 32 bytes (32, 48 or 64 hex digits)");
    return crypto.subtle.importKey("raw", raw, alg, false, ["encrypt", "decrypt"]);
  };

  // one raw AES block: CBC with a zero IV, first output block = AES_k(block)
  async function aesBlock(keyHex, blockHex) {
    const block = unhex(blockHex);
    if (block.length !== 16) throw new Error("a block is exactly 16 bytes (32 hex digits)");
    const k = await aesKey(unhex(keyHex), "AES-CBC");
    const out = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-CBC", iv: new Uint8Array(16) }, k, block));
    return out.slice(0, 16);
  }

  const chunks = (h, n = 32) => h.match(new RegExp(`.{1,${n}}`, "g")) || [];

  BookCalc.register({
    "05-one-time-pad-and-stream-ciphers.md": [
      ["calc-ttp", {
        title: "Two-time pad",
        fields: [
          { id: "m1", label: "message 1", value: "ATTACK AT DAWN" },
          { id: "m2", label: "message 2", value: "RETREAT AT TEN" },
          { id: "k", label: "pad (hex)", value: "8f1d2c3b4a596877869504a3b2c1", placeholder: "random hex bytes" }
        ],
        output: { label: "result", sub: "same pad twice" },
        compute({ m1, m2, k }) {
          const a = enc.encode(m1), b = enc.encode(m2), key = unhex(k);
          const n = Math.min(a.length, b.length);
          if (key.length < n) throw new Error(`the pad needs at least ${n} bytes`);
          const c1 = a.slice(0, n).map((v, i) => v ^ key[i]), c2 = b.slice(0, n).map((v, i) => v ^ key[i]);
          const x = c1.map((v, i) => v ^ c2[i]);
          const mx = a.slice(0, n).map((v, i) => v ^ b[i]);
          return lines(`c₁ = ${hex(c1)}`, `c₂ = ${hex(c2)}`, `c₁ ⊕ c₂ = ${hex(x)}`, `m₁ ⊕ m₂ = ${hex(mx)}`,
            hex(x) === hex(mx) ? "equal: the pad cancelled out" : "");
        }
      }]
    ],

    "06-block-ciphers-and-aes.md": [
      ["calc-aes", {
        title: "AES, one block (Web Crypto)",
        fields: [
          { id: "k", label: "key (hex)", value: "000102030405060708090a0b0c0d0e0f" },
          { id: "p", label: "block (hex)", value: "00112233445566778899aabbccddeeff" }
        ],
        output: { label: "ciphertext", sub: "AES-128/192/256" },
        async compute({ k, p }) {
          const c = await aesBlock(k, p);
          const p2 = unhex(p); p2[15] ^= 1;
          const c2 = await aesBlock(k, hex(p2));
          let d = 0; c.forEach((v, i) => { let x = v ^ c2[i]; while (x) { d += x & 1; x >>= 1; } });
          return lines(hex(c), `flip the last plaintext bit → ${hex(c2)}`, `${d} of 128 bits differ`);
        }
      }]
    ],

    "07-modes-of-operation.md": [
      ["calc-modes", {
        title: "AES-CBC and AES-CTR (Web Crypto)",
        fields: [
          { id: "k", label: "key (hex)", value: "2b7e151628aed2a6abf7158809cf4f3c" },
          { id: "iv", label: "IV / nonce", value: "000102030405060708090a0b0c0d0e0f" },
          { id: "m", label: "message", value: "YELLOW SUBMARINEYELLOW SUBMARINE" }
        ],
        output: { label: "ciphertext", sub: "one block per line" },
        async compute({ k, iv, m }) {
          const raw = unhex(k), ivb = unhex(iv);
          if (ivb.length !== 16) throw new Error("the IV is 16 bytes (32 hex digits)");
          const data = enc.encode(m);
          const cbc = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-CBC", iv: ivb }, await aesKey(raw, "AES-CBC"), data));
          const ctr = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-CTR", counter: ivb, length: 32 }, await aesKey(raw, "AES-CTR"), data));
          return lines("CBC (PKCS#7 padded):", chunks(hex(cbc)), "CTR (no padding):", chunks(hex(ctr)));
        }
      }]
    ],

    "08-macs-and-authenticated-encryption.md": [
      ["calc-gcm", {
        title: "AES-GCM seal and open (Web Crypto)",
        fields: [
          { id: "k", label: "key (hex)", value: "000102030405060708090a0b0c0d0e0f" },
          { id: "n", label: "nonce (hex)", value: "cafebabefacedbaddecaf888" },
          { id: "m", label: "message", value: "pay bob 10" },
          { id: "t", label: "tamper", value: "0", placeholder: "byte index to flip, or blank" }
        ],
        output: { label: "result", sub: "ciphertext ‖ 16-byte tag" },
        async compute({ k, n, m, t }) {
          const key = await aesKey(unhex(k), "AES-GCM");
          const iv = unhex(n);
          if (iv.length !== 12) throw new Error("the nonce is 12 bytes (24 hex digits)");
          const box = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, enc.encode(m)));
          const out = [`sealed = ${hex(box)}`];
          const ti = t.trim() === "" ? -1 : Number(t);
          const opened = box.slice();
          if (ti >= 0) {
            if (!Number.isInteger(ti) || ti >= box.length) throw new Error(`tamper index: 0 – ${box.length - 1}`);
            opened[ti] ^= 1;
            out.push(`flipped one bit of byte ${ti}`);
          }
          try {
            const pt = await crypto.subtle.decrypt({ name: "AES-GCM", iv }, key, opened);
            out.push(`opened: "${new TextDecoder().decode(pt)}"`);
          } catch (_) {
            out.push("✗ rejected: the tag does not match");
          }
          return lines(out);
        }
      }]
    ]
  });
})();
