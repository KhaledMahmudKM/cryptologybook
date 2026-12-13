"""chacha.py — ChaCha20, Poly1305 and ChaCha20-Poly1305 (RFC 8439), to be read.

Also a toy LFSR keystream for comparison. For learning only.
"""

import struct

MASK = 0xFFFFFFFF


def rotl(v, c):
    return ((v << c) & MASK) | (v >> (32 - c))


def quarter_round(s, a, b, c, d):
    s[a] = (s[a] + s[b]) & MASK; s[d] = rotl(s[d] ^ s[a], 16)
    s[c] = (s[c] + s[d]) & MASK; s[b] = rotl(s[b] ^ s[c], 12)
    s[a] = (s[a] + s[b]) & MASK; s[d] = rotl(s[d] ^ s[a], 8)
    s[c] = (s[c] + s[d]) & MASK; s[b] = rotl(s[b] ^ s[c], 7)


def chacha20_block(key, counter, nonce):
    """64 bytes of keystream from a 32-byte key, a 32-bit counter, a 12-byte nonce."""
    const = struct.unpack("<4I", b"expand 32-byte k")
    state = list(const) + list(struct.unpack("<8I", key)) + [counter] + list(struct.unpack("<3I", nonce))
    s = state[:]
    for _ in range(10):  # 20 rounds = 10 x (column round + diagonal round)
        quarter_round(s, 0, 4, 8, 12); quarter_round(s, 1, 5, 9, 13)
        quarter_round(s, 2, 6, 10, 14); quarter_round(s, 3, 7, 11, 15)
        quarter_round(s, 0, 5, 10, 15); quarter_round(s, 1, 6, 11, 12)
        quarter_round(s, 2, 7, 8, 13); quarter_round(s, 3, 4, 9, 14)
    return struct.pack("<16I", *[(x + y) & MASK for x, y in zip(s, state)])


def chacha20(key, nonce, data, counter=1):
    """Encrypt or decrypt (the same operation): XOR data with the keystream."""
    out = bytearray()
    for i in range(0, len(data), 64):
        ks = chacha20_block(key, counter + i // 64, nonce)
        out += bytes(a ^ b for a, b in zip(data[i:i + 64], ks))
    return bytes(out)


def poly1305(key, msg):
    """One-time authenticator: evaluate a polynomial at secret r, mod 2^130 - 5."""
    r = int.from_bytes(key[:16], "little") & 0x0FFFFFFC0FFFFFFC0FFFFFFC0FFFFFFF
    s = int.from_bytes(key[16:], "little")
    p = (1 << 130) - 5
    acc = 0
    for i in range(0, len(msg), 16):
        block = msg[i:i + 16] + b"\x01"
        acc = (acc + int.from_bytes(block, "little")) * r % p
    return ((acc + s) % (1 << 128)).to_bytes(16, "little")


def _pad16(b):
    return b"\x00" * (-len(b) % 16)


def aead_encrypt(key, nonce, plaintext, aad=b""):
    """ChaCha20-Poly1305: returns ciphertext + 16-byte tag."""
    otk = chacha20_block(key, 0, nonce)[:32]
    ct = chacha20(key, nonce, plaintext, 1)
    mac_data = aad + _pad16(aad) + ct + _pad16(ct) + struct.pack("<QQ", len(aad), len(ct))
    return ct + poly1305(otk, mac_data)


def aead_decrypt(key, nonce, data, aad=b""):
    ct, tag = data[:-16], data[-16:]
    otk = chacha20_block(key, 0, nonce)[:32]
    mac_data = aad + _pad16(aad) + ct + _pad16(ct) + struct.pack("<QQ", len(aad), len(ct))
    import hmac
    if not hmac.compare_digest(poly1305(otk, mac_data), tag):
        raise ValueError("authentication failed: ciphertext or AAD was modified")
    return chacha20(key, nonce, ct, 1)


def lfsr(seed, taps, n):
    """Toy Fibonacci LFSR: yields n bits. `taps` are bit positions XORed for feedback.
    Linear, so a few output bits reveal the whole state: never use for secrecy."""
    state, width = seed, max(taps) + 1
    out = []
    for _ in range(n):
        out.append(state & 1)
        fb = 0
        for t in taps:
            fb ^= (state >> t) & 1
        state = (state >> 1) | (fb << (width - 1))
    return out


if __name__ == "__main__":
    key = bytes(range(32))
    blk = chacha20_block(key, 1, bytes.fromhex("000000090000004a00000000"))
    assert blk[:16].hex() == "10f1e7e4d13b5915500fdd1fa32071c4", blk.hex()
    pt = (b"Ladies and Gentlemen of the class of '99: If I could offer you only one tip "
          b"for the future, sunscreen would be it.")
    ct = chacha20(key, bytes.fromhex("000000000000004a00000000"), pt, 1)
    assert ct[:16].hex() == "6e2e359a2568f98041ba0728dd0d6981", ct.hex()
    print("ChaCha20 matches RFC 8439 sections 2.3.2 and 2.4.2")
