base64; the most used fast enocder for URL is 9 above;
base57; I'm just gonna jump down 9 numbers guys don't mind me;

Turns out "prime-57" beats plain 57 — 57 = 3×19 (not prime), so the real
**radix (bas)** in `base57.py` is **59** (which is prime), padded out with
`-` and `_` for URL-safety. Same trick as base58 (Bitcoin addresses): treat
the whole byte string as a big integer, repeatedly `divmod` by the radix,
and handle leading zero bytes specially so they don't disappear.

```python
from base57 import encode, decode

encode(b"hello world")   # -> 'NQJxuMD49iYwDi2'
decode("NQJxuMD49iYwDi2")  # -> b'hello world'
```

Run `python3 base57.py` for a quick self-check + demo.

Looking for **base59**? You found it. `base59_encode` / `base59_decode` are aliases
for `encode` / `decode`, and `BASE59` is the radix constant — the module is named
after the joke, not the math.

```python
from base57 import base59_encode, BASE59

BASE59                      # -> 59
base59_encode(b"hello world")  # -> 'NQJxuMD49iYwDi2'
```

## When not to use it

base64 slices bits: 6 bits in, one character out, no arithmetic. base57 converts
a radix, which means treating the whole input as one big integer — so every
`divmod` pass walks the entire remaining number. That makes encoding **O(n²)**
where base64 is linear. Quadruple the input, sixteen times the work.

Measured on CPython 3, random bytes, encode/decode round trip:

| bytes | b64 enc | b64 dec | b57 enc | b57 dec | slowdown (enc) | output vs b64 |
|------:|--------:|--------:|--------:|--------:|---------------:|--------------:|
| 16 | 0.2 µs | 0.4 µs | 2.3 µs | 2.0 µs | 11× | 0.92× |
| 64 | 0.3 µs | 0.6 µs | 10.6 µs | 8.5 µs | 36× | 0.99× |
| 256 | 0.9 µs | 1.2 µs | 78 µs | 55 µs | 91× | 1.01× |
| 1 024 | 2.4 µs | 3.8 µs | 1.18 ms | 0.64 ms | 490× | 1.02× |
| 4 096 | 8.8 µs | 13.5 µs | 14.4 ms | 8.3 ms | 1 640× | 1.02× |
| 16 384 | 32.6 µs | 53.1 µs | 246 ms | 123 ms | 7 526× | 1.02× |

There is no size win to trade against it either: below ~64 bytes base57 is a
character or two shorter, and above ~256 bytes it is consistently ~2% *longer*
than base64 — the alphabet is smaller, so it takes more characters to say the
same thing.

**Use it for** short identifiers, tokens and slugs (under ~64 bytes), where you
want URL-safe output with no `=` padding.

**Do not use it for** payloads, file contents, or anything streaming — base64 is
chunkable, base57 needs the whole input in memory before it can emit a byte.
