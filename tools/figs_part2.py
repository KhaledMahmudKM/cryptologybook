"""figs_part2.py — figures for Part II, symmetric cryptography."""
import base64
import struct
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
from aes import encrypt_block, expand_key, sub_bytes, shift_rows, mix_columns, add_round_key  # noqa: E402
from chacha import lfsr  # noqa: E402
from modes import ecb_encrypt, cbc_encrypt  # noqa: E402
from svgkit import INK, DIM, GRID, ACC, TINT, WARN, s, text, rect, line, path, marker, box, svg, figure, title  # noqa: E402

XOR = "⊕"


def xor_node(cx, cy, r=12):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" style="{s(fill="none", stroke=DIM, stroke_width=1.5)}"/>'
            f'<line x1="{cx - r}" y1="{cy}" x2="{cx + r}" y2="{cy}" style="{s(stroke=DIM, stroke_width=1.5)}"/>'
            f'<line x1="{cx}" y1="{cy - r}" x2="{cx}" y2="{cy + r}" style="{s(stroke=DIM, stroke_width=1.5)}"/>')


# ---------------------------------------------------------------------------
def fig_otp():
    m = "01001000 01001001"   # "HI"
    k = "10110011 00011101"
    c = "".join(" " if a == " " else str(int(a) ^ int(b)) for a, b in zip(m, k))
    body = title("One-time pad: XOR with a random key as long as the message",
                 "Each ciphertext bit is a message bit flipped, or not, by a fair coin")
    rows = [("message m", m, "H I"), ("key k (random)", k, ""), ("ciphertext m ⊕ k", c, "")]
    x0, dx = 220, 26
    for r, (lab, bits, note) in enumerate(rows):
        y = 96 + r * 58
        body.append(text(x0 - 16, y + 5, lab, 13, INK, 600, "end"))
        x = x0
        for ch in bits:
            if ch == " ":
                x += 14
                continue
            hi = r == 2
            body.append(rect(x, y - 16, 22, 30, rx=4, stroke=GRID, fill=ACC if hi and ch == "1" else (DIM if ch == "1" else "none"), opacity=0.25 if ch == "1" else None))
            body.append(text(x + 11, y + 5, ch, 14, INK, 600, "middle", mono=True))
            x += dx
    body.append(text(24, 280, "Decrypt with the same operation: (m ⊕ k) ⊕ k = m. Any message of this length is equally likely.", 12.5, DIM))
    return figure(svg(760, 300, "One-time pad bit by bit", body),
                  "Figure 5.1. XOR one-time pad on the letters HI.")


def fig_two_time():
    mk = "p2-a"
    body = [marker(mk)] + title("Reusing a pad cancels the key: c₁ ⊕ c₂ = m₁ ⊕ m₂")
    body += [
        box(120, 100, 170, 48, "c₁ = m₁ ⊕ k"), box(120, 190, 170, 48, "c₂ = m₂ ⊕ k"),
        xor_node(300, 145, 14),
        path("M205 100 H260 Q300 100 300 131", arrow=mk), path("M205 190 H260 Q300 190 300 159", arrow=mk),
        path("M314 145 H372", arrow=mk),
        box(470, 145, 190, 52, "m₁ ⊕ m₂", True, 15, "no key left"),
        text(580, 136, "guess a word in m₁ →", 11.5, DIM), text(580, 154, "read a piece of m₂", 11.5, DIM),
        text(24, 262, "Spaces and common words (\" the \") stand out, so both messages unravel. The Venona project broke Soviet traffic this way.", 12, DIM),
    ]
    return figure(svg(760, 282, "Two-time pad", body),
                  "Figure 5.2. The two-time pad. The key disappears; only the two messages remain, mixed.")


def fig_stream():
    mk = "p2-s"
    body = [marker(mk)] + title("A stream cipher stretches a short key into a long keystream")
    body += [
        box(110, 110, 150, 48, "key (256 bits)"), box(110, 180, 150, 48, "nonce (96 bits)"),
        box(340, 145, 180, 64, "keystream generator", True, 13, "ChaCha20, AES-CTR"),
        path("M185 110 H220 Q240 110 240 130 V140 H250", arrow=mk), path("M185 180 H220 Q240 180 240 160 V150 H250", arrow=mk),
        path("M430 145 H496", arrow=mk), xor_node(510, 145, 14),
        text(462, 136, "keystream", 11, DIM, anchor="middle"),
        box(510, 72, 140, 40, "plaintext"), path("M510 92 V131", arrow=mk),
        path("M524 145 H586", arrow=mk), box(660, 145, 130, 44, "ciphertext"),
        text(24, 248, "The nonce must never repeat under one key: the same key and nonce give the same keystream, which is a two-time pad.", 12, DIM),
    ]
    return figure(svg(760, 268, "Stream cipher structure", body),
                  "Figure 5.3. A stream cipher is a one-time pad with a pseudorandom pad.")


def fig_lfsr():
    mk = "p2-l"
    bits = lfsr(0b1001, [0, 3], 15)
    body = [marker(mk)] + title("A 4-bit LFSR: shift right, feed back the XOR of two taps",
                                "Feedback polynomial x⁴ + x³ + 1 (taps at bits 0 and 3); period 2⁴ − 1 = 15")
    x0, w = 220, 60
    state = [1, 0, 0, 1]  # bit3..bit0 from seed 0b1001
    for i, b in enumerate(state):
        body.append(rect(x0 + i * w, 90, w - 8, 44, stroke=DIM))
        body.append(text(x0 + i * w + (w - 8) / 2, 118, str(b), 15, INK, 600, "middle", mono=True))
        body.append(text(x0 + i * w + (w - 8) / 2, 150, f"bit {3 - i}", 11, DIM, anchor="middle"))
    body.append(path(f"M{x0 + 4 * w - 8} 112 H{x0 + 4 * w + 50}", arrow=mk))
    body.append(text(x0 + 4 * w + 58, 116, "output bit", 12, DIM))
    xn = x0 + 4 * w - 34
    body.append(xor_node(x0 - 50, 112, 12))
    body.append(path(f"M{x0 + 3 * w + 22} 90 V64 H{x0 - 50} V100", arrow=mk))
    body.append(path(f"M{x0 + 22} 90 V74 H{x0 - 40} V102", arrow=None))
    body.append(path(f"M{x0 - 38} 112 H{x0 - 2}", arrow=mk))
    body.append(text(24, 200, "output: " + " ".join(map(str, bits)), 13, INK, 600, mono=True))
    body.append(text(24, 226, "Looks random, but it is linear: 2n output bits reveal an n-bit register (Berlekamp–Massey).", 12, DIM))
    return figure(svg(760, 246, "Linear feedback shift register", body),
                  "Figure 5.4. LFSRs are fast in hardware and useless alone: their linearity gives them away.")


# ---------------------------------------------------------------------------
KEY = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
PT = bytes.fromhex("00112233445566778899aabbccddeeff")


def grid(x, y, state, label, hl=None, cell=28):
    out = [text(x + 2 * cell, y - 10, label, 12, INK, 600, "middle")]
    for c in range(4):
        for r in range(4):
            v = state[r + 4 * c]
            on = hl is not None and (r + 4 * c) in hl
            out.append(rect(x + c * cell, y + r * cell, cell - 2, cell - 2, rx=3, stroke=GRID, fill=ACC if on else "none", opacity=0.25))
            out.append(text(x + c * cell + (cell - 2) / 2, y + r * cell + 18, f"{v:02x}", 11.5, INK, 600 if on else 400, "middle", mono=True))
    return out


def fig_aes_round():
    ks = expand_key(KEY)
    s0 = add_round_key(list(PT), ks[0])
    s1 = sub_bytes(s0)
    s2 = shift_rows(s1)
    s3 = mix_columns(s2)
    s4 = add_round_key(s3, ks[1])
    mk = "p2-r"
    body = [marker(mk)] + title("One AES round: four steps on a 4 × 4 grid of bytes",
                                "Round 1 of the FIPS 197 example (key 000102…0f, plaintext 00112233…ff). Shaded: where byte (0,0) goes")
    xs = [24, 172, 320, 468, 616]
    labs = ["start of round", "SubBytes", "ShiftRows", "MixColumns", "AddRoundKey"]
    hls = [{0}, {0}, {0}, {0, 1, 2, 3}, {0, 1, 2, 3}]
    for x, st, lab, hl in zip(xs, [s0, s1, s2, s3, s4], labs, hls):
        body += grid(x, 92, st, lab, hl)
    for a, b in zip(xs, xs[1:]):
        body.append(path(f"M{a + 114} 148 H{b - 6}", arrow=mk))
    notes = ["", "each byte through the S-box", "row r rotates left by r", "each column mixed in GF(2⁸)", "XOR the round key"]
    for x, n in zip(xs, notes):
        body.append(text(x + 56, 222, n, 10.5, DIM, anchor="middle"))
    body.append(text(24, 256, "Ten such rounds (the last without MixColumns) make AES-128. After two rounds every output byte depends on every input byte.", 12, DIM))
    return figure(svg(760, 276, "One AES round", body),
                  "Figure 6.1. SubBytes gives confusion; ShiftRows and MixColumns give diffusion; AddRoundKey brings in the key.")


def fig_avalanche():
    c1 = encrypt_block(KEY, PT)
    pt2 = bytes([PT[0] ^ 1]) + PT[1:]
    c2 = encrypt_block(KEY, pt2)
    diff = [((a ^ b) >> (7 - i)) & 1 for a, b in zip(c1, c2) for i in range(8)]
    body = title(f"Flip one plaintext bit and {sum(diff)} of 128 ciphertext bits change",
                 "Each square is one ciphertext bit; shaded bits differ between the two ciphertexts")
    x0, y0, c = 24, 80, 22.5
    for i, d in enumerate(diff):
        x, y = x0 + (i % 32) * c, y0 + (i // 32) * c
        body.append(rect(x, y, c - 3, c - 3, rx=3, stroke=GRID, fill=ACC if d else "none", opacity=0.6))
    body.append(text(24, 190, f"c₁ = {c1.hex()}", 12, INK, mono=True))
    body.append(text(24, 210, f"c₂ = {c2.hex()}", 12, INK, mono=True))
    return figure(svg(760, 230, "Avalanche effect in AES", body),
                  "Figure 6.2. The avalanche effect: about half the bits change, in no visible pattern.")


# ---------------------------------------------------------------------------
def _png(width, height, rows):
    """Minimal RGB PNG writer: rows is a list of lists of (r, g, b)."""
    raw = b"".join(b"\x00" + bytes(v for px in row for v in px) for row in rows)
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def _lock_bitmap(w=128, h=96):
    """A padlock whose edges sit on 16-pixel block boundaries."""
    img = [[0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            if 32 <= x < 96 and 44 <= y < 88:
                img[y][x] = 2                                   # body
            if 48 <= x < 64 + 16 and 56 <= y < 76 and 56 <= x < 72:
                img[y][x] = 0                                   # keyhole
            dx, dy = x - 64, y - 44
            r = (dx * dx + dy * dy) ** 0.5
            if y < 44 and 18 <= r <= 28:
                img[y][x] = 1                                   # shackle
    return img


def fig_ecb_image():
    key = bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c")
    bm = _lock_bitmap()
    w, h = len(bm[0]), len(bm)
    vals = {0: 0xF0, 1: 0x60, 2: 0x20}
    data = bytes(vals[v] for row in bm for v in row)
    ecb = ecb_encrypt(key, data)[:len(data)]
    cbc = cbc_encrypt(key, bytes(16), data)[:len(data)]
    pal = {0xF0: (238, 242, 247), 0x60: (120, 150, 190), 0x20: (40, 80, 140)}

    def rgb(b, plain=False):
        if plain:
            return pal[b]
        # map a ciphertext byte to a blue-grey shade
        t = b / 255
        return (int(40 + 200 * t), int(80 + 165 * t), int(140 + 110 * t))

    def uri(bs, plain=False):
        rows = [[rgb(bs[y * w + x], plain) for x in range(w)] for y in range(h)]
        return "data:image/png;base64," + base64.b64encode(_png(w, h, rows)).decode()

    body = title("ECB leaks the picture; CBC hides it", "A 128 × 96 image, one byte per pixel, encrypted with AES-128. Each 16-pixel run is one block")
    for i, (lab, u) in enumerate([("plaintext", uri(data, True)), ("ECB", uri(ecb)), ("CBC", uri(cbc))]):
        x = 24 + i * 248
        body.append(f'<image x="{x}" y="78" width="224" height="168" href="{u}" style="image-rendering:pixelated"/>')
        body.append(rect(x, 78, 224, 168, rx=0, stroke=GRID))
        body.append(text(x + 112, 268, lab, 13, INK, 600, "middle"))
    return figure(svg(760, 288, "ECB versus CBC on an image", body),
                  "Figure 7.1. The ECB penguin, as a padlock: equal plaintext blocks give equal ciphertext blocks.")


def _chain(kind):
    mk = f"p2-{kind}"
    body = [marker(mk)]
    xs = [170, 400, 630]
    for i, x in enumerate(xs):
        body.append(box(x, 90, 120, 36, f"P{i + 1}"))
        if kind == "cbc":
            body.append(path(f"M{x} 108 V136", arrow=mk))
            body.append(xor_node(x, 150))
            body.append(path(f"M{x} 164 V192", arrow=mk))
            body.append(box(x, 214, 120, 40, "AES_k", True))
            body.append(path(f"M{x} 234 V262", arrow=mk))
            body.append(box(x, 282, 120, 36, f"C{i + 1}"))
            if i < 2:
                body.append(path(f"M{x} 300 V316 H{(x + xs[i + 1]) / 2} V150 H{xs[i + 1] - 16}", arrow=mk))
        else:
            body.append(box(x, 172, 150, 40, f"AES_k(nonce‖{i + 1})", True, 12))
            body.append(path(f"M{x} 192 V222", arrow=mk))
            body.append(xor_node(x, 236))
            body.append(path(f"M{x} 108 V114 H{x - 80} V236 H{x - 16}", arrow=mk))
            body.append(path(f"M{x} 250 V264", arrow=mk))
            body.append(box(x, 282, 120, 36, f"C{i + 1}"))
    if kind == "cbc":
        body.append(box(50, 150, 64, 32, "IV"))
        body.append(path("M82 150 H154", arrow=mk))
    return body


def fig_cbc():
    body = title("CBC: each block is XORed with the previous ciphertext before encryption") + _chain("cbc")
    body.append(text(24, 344, "Encryption is sequential; a random, unpredictable IV makes equal messages encrypt differently.", 12, DIM))
    return figure(svg(760, 362, "CBC mode", body), "Figure 7.2. Cipher block chaining.")


def fig_ctr():
    body = title("CTR: encrypt a counter, XOR the result into the plaintext") + _chain("ctr")
    body.append(text(24, 344, "Blocks are independent, so CTR runs in parallel and needs no padding. Never reuse a nonce.", 12, DIM))
    return figure(svg(760, 362, "CTR mode", body), "Figure 7.3. Counter mode turns a block cipher into a stream cipher.")


def fig_etm():
    mk = "p2-e"
    body = [marker(mk)] + title("Encrypt-then-MAC: check the tag before touching the ciphertext")
    body += [
        box(90, 110, 130, 40, "plaintext"), path("M155 110 H213", arrow=mk),
        box(290, 110, 150, 48, "Encrypt", True, 13, "key k₁"), path("M365 110 H423", arrow=mk),
        box(500, 110, 140, 40, "ciphertext"), path("M500 130 V172", arrow=mk),
        box(500, 196, 150, 48, "MAC", True, 13, "key k₂"), path("M575 196 H633", arrow=mk),
        box(690, 196, 100, 40, "tag"),
        text(24, 270, "Send ciphertext ‖ tag. The receiver recomputes the tag first and rejects any change, so a tampered", 12, DIM),
        text(24, 288, "ciphertext never reaches the decryption code. GCM and ChaCha20-Poly1305 build this in.", 12, DIM),
    ]
    return figure(svg(760, 306, "Encrypt then MAC", body), "Figure 8.1. The safe way to combine a cipher and a MAC.")


FIGS = {
    "otp": fig_otp, "two-time": fig_two_time, "stream": fig_stream, "lfsr": fig_lfsr,
    "aes-round": fig_aes_round, "avalanche": fig_avalanche,
    "ecb-image": fig_ecb_image, "cbc": fig_cbc, "ctr": fig_ctr, "etm": fig_etm,
}
