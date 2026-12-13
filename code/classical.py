"""classical.py — Caesar and Vigenère ciphers, and how to break them.

Works on the 26 letters A–Z; everything else is dropped. For learning.
"""

from collections import Counter

A = ord("A")

# Approximate English letter frequencies (percent), A..Z.
# Typical published values; any large English text gives similar numbers.
ENGLISH = [8.2, 1.5, 2.8, 4.3, 12.7, 2.2, 2.0, 6.1, 7.0, 0.15, 0.77, 4.0, 2.4,
           6.7, 7.5, 1.9, 0.095, 6.0, 6.3, 9.1, 2.8, 0.98, 2.4, 0.15, 2.0, 0.074]


def clean(text):
    return "".join(c for c in text.upper() if "A" <= c <= "Z")


def caesar(text, shift):
    return "".join(chr((ord(c) - A + shift) % 26 + A) for c in clean(text))


def vigenere(text, key, decrypt=False):
    k = [ord(c) - A for c in clean(key)]
    sign = -1 if decrypt else 1
    return "".join(chr((ord(c) - A + sign * k[i % len(k)]) % 26 + A)
                   for i, c in enumerate(clean(text)))


def frequencies(text):
    """Percent of each letter A..Z in text."""
    t = clean(text)
    n = Counter(t)
    return [100 * n[chr(A + i)] / max(1, len(t)) for i in range(26)]


def chi_squared(text):
    """How far text's letter counts are from English (lower = more English)."""
    t = clean(text)
    n = Counter(t)
    return sum((n[chr(A + i)] - len(t) * e / 100) ** 2 / (len(t) * e / 100)
               for i, e in enumerate(ENGLISH))


def break_caesar(ciphertext):
    """Try all 26 shifts; return (shift, plaintext) that looks most English."""
    best = min(range(26), key=lambda s: chi_squared(caesar(ciphertext, -s)))
    return best, caesar(ciphertext, -best)


def index_of_coincidence(text):
    """Chance that two letters picked at random from text are equal.
    About 0.066 for English, 0.038 for uniformly random letters."""
    t = clean(text)
    n = Counter(t)
    N = len(t)
    return sum(v * (v - 1) for v in n.values()) / max(1, N * (N - 1))


def guess_key_length(ciphertext, max_len=12):
    """Key length whose columns look most like English (highest average IoC)."""
    t = clean(ciphertext)
    scores = {L: sum(index_of_coincidence(t[i::L]) for i in range(L)) / L
              for L in range(1, max_len + 1)}
    return max(scores, key=lambda L: scores[L] - 0.002 * L), scores


def break_vigenere(ciphertext, max_len=12):
    """Guess the key length, then break each column as a Caesar cipher."""
    t = clean(ciphertext)
    L, _ = guess_key_length(t, max_len)
    key = "".join(chr(A + break_caesar(t[i::L])[0]) for i in range(L))
    return key, vigenere(t, key, decrypt=True)


SAMPLE = (
    "Cryptography is the practice of keeping secrets in plain sight. For most of history it was "
    "an art practised by soldiers and diplomats, who trusted that an enemy who did not know the "
    "method could not read the message. That trust was misplaced again and again. Letters that "
    "appear often in the language still appear often in the ciphertext, and a patient analyst "
    "with pencil and paper could count them and recover the key. Modern ciphers are designed so "
    "that the ciphertext looks like random noise to anyone who does not hold the key, even when "
    "the method is published for the whole world to study."
)

if __name__ == "__main__":
    c = caesar("ATTACK AT DAWN", 3)
    print(c, break_caesar(caesar(SAMPLE, 7))[0])
    v = vigenere(SAMPLE, "LEMON")
    print(break_vigenere(v)[0])
