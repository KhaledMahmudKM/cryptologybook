"""mt.py — predicting Python's `random` module (Mersenne Twister MT19937).

`random` is built for simulations, not secrets. Its whole state is 624
32-bit words, and every output is a reversible scramble ("tempering") of
one state word. So 624 consecutive outputs reveal the state, and from
then on every future output.
"""


def untemper(y):
    """Invert MT19937's output tempering, recovering one state word."""
    y ^= y >> 18
    y ^= (y << 15) & 0xEFC60000
    t = y
    for _ in range(4):                       # undo y ^= (y << 7) & 0x9D2C5680
        t = y ^ ((t << 7) & 0x9D2C5680)
    y = t & 0xFFFFFFFF
    t = y
    for _ in range(2):                       # undo y ^= y >> 11
        t = y ^ (t >> 11)
    return t & 0xFFFFFFFF


class MT19937:
    """A from-scratch MT19937 that can start from a recovered state."""

    def __init__(self, state, index=624):
        self.mt, self.index = list(state), index

    def _twist(self):
        mt = self.mt
        for i in range(624):
            y = (mt[i] & 0x80000000) | (mt[(i + 1) % 624] & 0x7FFFFFFF)
            mt[i] = mt[(i + 397) % 624] ^ (y >> 1) ^ (0x9908B0DF if y & 1 else 0)
        self.index = 0

    def next32(self):
        if self.index >= 624:
            self._twist()
        y = self.mt[self.index]
        self.index += 1
        y ^= y >> 11
        y ^= (y << 7) & 0x9D2C5680
        y ^= (y << 15) & 0xEFC60000
        y ^= y >> 18
        return y & 0xFFFFFFFF


def clone(outputs):
    """Given 624 consecutive getrandbits(32) outputs, return a generator in sync."""
    return MT19937([untemper(o) for o in outputs[:624]])


if __name__ == "__main__":
    import random
    rng = random.Random(2026)
    seen = [rng.getrandbits(32) for _ in range(624)]
    twin = clone(seen)
    assert all(twin.next32() == rng.getrandbits(32) for _ in range(1000))
    print("cloned: predicted the next 1000 outputs")
