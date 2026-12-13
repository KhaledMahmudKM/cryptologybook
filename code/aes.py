"""aes.py — AES (FIPS 197) written out to be read, plus GF(2^8) arithmetic.

Supports 128-, 192- and 256-bit keys, one 16-byte block at a time.
Slow and not constant-time: for learning only. Checked against the
FIPS 197 Appendix C test vectors (run this file).
"""

# ---------------------------------------------------------------------------
# GF(2^8): bytes are polynomials over GF(2), reduced mod x^8 + x^4 + x^3 + x + 1
# ---------------------------------------------------------------------------

def xtime(a):
    """Multiply by x (that is, by 0x02)."""
    a <<= 1
    return (a ^ 0x11B) & 0xFF if a & 0x100 else a


def gf_mul(a, b):
    """Multiply two bytes in GF(2^8): shift-and-add, with XOR as addition."""
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = xtime(a)
        b >>= 1
    return r


def gf_inv(a):
    """Multiplicative inverse in GF(2^8) (0 maps to 0): a^254 = a^-1."""
    r, e = 1, 254
    while e:
        if e & 1:
            r = gf_mul(r, a)
        a = gf_mul(a, a)
        e >>= 1
    return r


def _sbox_entry(a):
    b = gf_inv(a)
    # affine map: b ^ rotl(b,1) ^ rotl(b,2) ^ rotl(b,3) ^ rotl(b,4) ^ 0x63
    r = b
    for i in range(1, 5):
        r ^= ((b << i) | (b >> (8 - i))) & 0xFF
    return r ^ 0x63


SBOX = [_sbox_entry(a) for a in range(256)]
INV_SBOX = [SBOX.index(i) for i in range(256)]

# ---------------------------------------------------------------------------
# The round steps. The state is 16 bytes in column order: s[r + 4c].
# ---------------------------------------------------------------------------

def sub_bytes(s):
    return [SBOX[b] for b in s]


def inv_sub_bytes(s):
    return [INV_SBOX[b] for b in s]


def shift_rows(s):
    """Row r moves left by r places: new[r, c] = old[r, c + r]."""
    return [s[r + 4 * ((c + r) % 4)] for c in range(4) for r in range(4)]


def inv_shift_rows(s):
    return [s[r + 4 * ((c - r) % 4)] for c in range(4) for r in range(4)]


def _mix(col, m):
    return [gf_mul(m[i][0], col[0]) ^ gf_mul(m[i][1], col[1]) ^
            gf_mul(m[i][2], col[2]) ^ gf_mul(m[i][3], col[3]) for i in range(4)]


MIX = [[2, 3, 1, 1], [1, 2, 3, 1], [1, 1, 2, 3], [3, 1, 1, 2]]
INV_MIX = [[14, 11, 13, 9], [9, 14, 11, 13], [13, 9, 14, 11], [11, 13, 9, 14]]


def mix_columns(s, m=MIX):
    out = []
    for c in range(4):
        out += _mix(s[4 * c:4 * c + 4], m)
    return out


def inv_mix_columns(s):
    return mix_columns(s, INV_MIX)


def add_round_key(s, k):
    return [a ^ b for a, b in zip(s, k)]


# ---------------------------------------------------------------------------
# Key expansion
# ---------------------------------------------------------------------------

def expand_key(key):
    """Round keys (16 bytes each) for a 16-, 24- or 32-byte key."""
    nk = len(key) // 4
    if len(key) not in (16, 24, 32):
        raise ValueError("AES keys are 16, 24 or 32 bytes")
    rounds = nk + 6
    w = [list(key[4 * i:4 * i + 4]) for i in range(nk)]
    rcon = 1
    for i in range(nk, 4 * (rounds + 1)):
        t = list(w[i - 1])
        if i % nk == 0:
            t = t[1:] + t[:1]
            t = [SBOX[b] for b in t]
            t[0] ^= rcon
            rcon = xtime(rcon)
        elif nk > 6 and i % nk == 4:
            t = [SBOX[b] for b in t]
        w.append([a ^ b for a, b in zip(w[i - nk], t)])
    return [sum(w[4 * r:4 * r + 4], []) for r in range(rounds + 1)]


# ---------------------------------------------------------------------------
# One block
# ---------------------------------------------------------------------------

def encrypt_block(key, block, trace=None):
    ks = expand_key(key)
    s = add_round_key(list(block), ks[0])
    if trace is not None:
        trace.append(("round 0 (AddRoundKey)", bytes(s)))
    for r in range(1, len(ks)):
        s = shift_rows(sub_bytes(s))
        if r != len(ks) - 1:
            s = mix_columns(s)
        s = add_round_key(s, ks[r])
        if trace is not None:
            trace.append((f"round {r}", bytes(s)))
    return bytes(s)


def decrypt_block(key, block):
    ks = expand_key(key)
    s = add_round_key(list(block), ks[-1])
    for r in range(len(ks) - 2, -1, -1):
        s = inv_sub_bytes(inv_shift_rows(s))
        s = add_round_key(s, ks[r])
        if r != 0:
            s = inv_mix_columns(s)
    return bytes(s)


if __name__ == "__main__":
    pt = bytes.fromhex("00112233445566778899aabbccddeeff")
    vectors = {
        "000102030405060708090a0b0c0d0e0f": "69c4e0d86a7b0430d8cdb78070b4c55a",
        "000102030405060708090a0b0c0d0e0f1011121314151617": "dda97ca4864cdfe06eaf70a0ec0d7191",
        "000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f": "8ea2b7ca516745bfeafc49904b496089",
    }
    for k, ct in vectors.items():
        key = bytes.fromhex(k)
        c = encrypt_block(key, pt)
        assert c.hex() == ct and decrypt_block(key, c) == pt, k
    assert gf_mul(0x57, 0x83) == 0xC1 and gf_mul(0x57, 0x13) == 0xFE
    assert SBOX[0x53] == 0xED
    print("AES-128/192/256 match FIPS 197 Appendix C; GF(2^8) examples match section 4.")
