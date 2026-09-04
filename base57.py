"""base57: URL-safe radix-59 encoding (name is "57", base is 59 — 59 is prime, 57 isn't)."""

ALPHABET = "23456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz-_"
BASE = len(ALPHABET)
assert BASE == 59

# The joke is the name; the radix is real. Aliases so anyone searching for the
# honest number still lands here.
BASE59 = BASE
RADIX = BASE


def encode(data: bytes) -> str:
    n = int.from_bytes(data, "big")
    chars = []
    while n > 0:
        n, r = divmod(n, BASE)
        chars.append(ALPHABET[r])
    chars.reverse()

    leading_zeros = 0
    for b in data:
        if b == 0:
            leading_zeros += 1
        else:
            break

    return ALPHABET[0] * leading_zeros + "".join(chars)


def decode(s: str) -> bytes:
    n = 0
    for ch in s:
        n = n * BASE + ALPHABET.index(ch)

    leading_zeros = 0
    for ch in s:
        if ch == ALPHABET[0]:
            leading_zeros += 1
        else:
            break

    body = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return b"\x00" * leading_zeros + body


base59_encode = encode
base59_decode = decode


if __name__ == "__main__":
    for sample in [b"", b"a", b"hello world", b"\x00\x00abc", b"\x00"]:
        encoded = encode(sample)
        decoded = decode(encoded)
        assert decoded == sample, (sample, encoded, decoded)

    demo = b"hello world"
    print(f"{demo!r} -> {encode(demo)!r} -> {decode(encode(demo))!r}")
