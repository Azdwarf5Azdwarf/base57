"""base57: URL-safe radix-59 encoding (name is "57", default base is 59 — 59 is prime, 57 isn't).

Optional radix=57 drops '-' and '_' so last digit ≡ n (mod 57).
Because 57 = 3×19, that last digit also determines n mod 19 ("Dennis box").
That leftover is optional metadata, not a clock and not security.
"""

ALPHABET_59 = "23456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz-_"
ALPHABET_57 = "23456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
ALPHABETS = {59: ALPHABET_59, 57: ALPHABET_57}
assert len(ALPHABET_59) == 59 and len(ALPHABET_57) == 57

BASE = 59  # default, kept for old imports
ALPHABET = ALPHABET_59


def _alphabet(radix: int) -> str:
    try:
        return ALPHABETS[radix]
    except KeyError:
        raise ValueError(f"radix must be 57 or 59, got {radix}") from None


def encode(data: bytes, radix: int = 59) -> str:
    alphabet = _alphabet(radix)
    base = len(alphabet)
    n = int.from_bytes(data, "big")
    chars = []
    while n > 0:
        n, r = divmod(n, base)
        chars.append(alphabet[r])
    chars.reverse()

    leading_zeros = 0
    for b in data:
        if b == 0:
            leading_zeros += 1
        else:
            break

    return alphabet[0] * leading_zeros + "".join(chars)


def decode(s: str, radix: int = 59) -> bytes:
    alphabet = _alphabet(radix)
    base = len(alphabet)
    n = 0
    for ch in s:
        idx = alphabet.find(ch)
        if idx < 0:
            raise ValueError(f"invalid character {ch!r} in base{radix} string")
        n = n * base + idx

    leading_zeros = 0
    for ch in s:
        if ch == alphabet[0]:
            leading_zeros += 1
        else:
            break

    if n == 0:
        return b"\x00" * leading_zeros
    body = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return b"\x00" * leading_zeros + body


def phase19(data: bytes) -> int:
    """Remainder after packing into 19s. Metaphor only: 1 ≈ one tick to 12."""
    if not data:
        return 0
    return int.from_bytes(data, "big") % 19


if __name__ == "__main__":
    for sample in [b"", b"a", b"hello world", b"\x00\x00abc", b"\x00"]:
        for radix in (59, 57):
            encoded = encode(sample, radix=radix)
            decoded = decode(encoded, radix=radix)
            assert decoded == sample, (radix, sample, encoded, decoded)
            assert phase19(decoded) == phase19(sample)

    demo = b"hello world"
    print(f"{demo!r} -> {encode(demo)!r} -> {decode(encode(demo))!r} phase19={phase19(demo)}")
    print("57:", encode(demo, radix=57))
    try:
        decode("hello+", radix=59)
        raise SystemExit("expected ValueError")
    except ValueError as e:
        print("invalid:", e)
