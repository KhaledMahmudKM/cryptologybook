"""modes.py — block cipher modes of operation on top of aes.py: ECB, CBC, CTR, GCM.

Written to be read, not deployed. AES itself is in aes.py.
"""

from aes import encrypt_block, decrypt_block


def xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def pad(data, n=16):
    """PKCS#7: append k bytes of value k (1 <= k <= n)."""
    k = n - len(data) % n
    return data + bytes([k]) * k


def unpad(data, n=16):
    k = data[-1] if data else 0
    if not 1 <= k <= n or data[-k:] != bytes([k]) * k:
        raise ValueError("bad padding")
    return data[:-k]


def blocks(data, n=16):
    return [data[i:i + n] for i in range(0, len(data), n)]


# ---- ECB: each block on its own. Equal blocks give equal ciphertext. ----
def ecb_encrypt(key, pt):
    return b"".join(encrypt_block(key, b) for b in blocks(pad(pt)))


def ecb_decrypt(key, ct):
    return unpad(b"".join(decrypt_block(key, b) for b in blocks(ct)))


# ---- CBC: XOR each block with the previous ciphertext block (IV first). ----
def cbc_encrypt(key, iv, pt):
    out, prev = [], iv
    for b in blocks(pad(pt)):
        prev = encrypt_block(key, xor(b, prev))
        out.append(prev)
    return b"".join(out)


def cbc_decrypt(key, iv, ct):
    out, prev = [], iv
    for c in blocks(ct):
        out.append(xor(decrypt_block(key, c), prev))
        prev = c
    return unpad(b"".join(out))


# ---- CTR: encrypt a counter to make a keystream, XOR it in. No padding. ----
def ctr_keystream(key, nonce, nblocks, start=0):
    """nonce: 12 bytes; counter: 4 bytes big-endian (as in GCM)."""
    return b"".join(encrypt_block(key, nonce + (start + i).to_bytes(4, "big")) for i in range(nblocks))


def ctr(key, nonce, data, start=0):
    ks = ctr_keystream(key, nonce, (len(data) + 15) // 16, start)
    return xor(data, ks)


# ---- GCM: CTR encryption + GHASH, a polynomial MAC over GF(2^128). ----
R = 0xE1000000000000000000000000000000


def gf128_mul(x, y):
    """Multiply in GF(2^128) with GCM's bit order (NIST SP 800-38D, Algorithm 1)."""
    z, v = 0, y
    for i in range(127, -1, -1):
        if (x >> i) & 1:
            z ^= v
        v = (v >> 1) ^ R if v & 1 else v >> 1
    return z


def ghash(h, aad, ct):
    def chunks(b):
        b = b + b"\x00" * (-len(b) % 16)
        return [int.from_bytes(b[i:i + 16], "big") for i in range(0, len(b), 16)]
    y = 0
    for c in chunks(aad) + chunks(ct) + [(len(aad) * 8) << 64 | (len(ct) * 8)]:
        y = gf128_mul(y ^ c, h)
    return y


def gcm_encrypt(key, nonce, pt, aad=b""):
    """nonce: 12 bytes. Returns ciphertext + 16-byte tag."""
    h = int.from_bytes(encrypt_block(key, bytes(16)), "big")
    ct = ctr(key, nonce, pt, start=2)
    s = ghash(h, aad, ct)
    tag = xor(encrypt_block(key, nonce + (1).to_bytes(4, "big")), s.to_bytes(16, "big"))
    return ct + tag


def gcm_decrypt(key, nonce, data, aad=b""):
    import hmac
    ct, tag = data[:-16], data[-16:]
    h = int.from_bytes(encrypt_block(key, bytes(16)), "big")
    s = ghash(h, aad, ct)
    want = xor(encrypt_block(key, nonce + (1).to_bytes(4, "big")), s.to_bytes(16, "big"))
    if not hmac.compare_digest(want, tag):
        raise ValueError("authentication failed")
    return ctr(key, nonce, ct, start=2)


if __name__ == "__main__":
    import os
    key, iv, nonce = os.urandom(16), os.urandom(16), os.urandom(12)
    msg = b"Modes of operation turn a 16-byte block cipher into a message cipher."
    assert ecb_decrypt(key, ecb_encrypt(key, msg)) == msg
    assert cbc_decrypt(key, iv, cbc_encrypt(key, iv, msg)) == msg
    assert ctr(key, nonce, ctr(key, nonce, msg)) == msg
    assert gcm_decrypt(key, nonce, gcm_encrypt(key, nonce, msg, b"hdr"), b"hdr") == msg
    print("ECB, CBC, CTR and GCM round-trip")
