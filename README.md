base64; the most used fast enocder for URL is 9 above;
base57; I'm just gonna jump down 9 numbers guys don't mind me;

Turns out "prime-57" isn't prime at all — 57 = 3×19 — so the real
**radix (bas)** in `base57.py` is **59** (which is), padded out with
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

## The prime is a red herring

The radix is 59 because 59 is prime and that reads better than 57. It buys
nothing. Radix conversion is bijective for any base ≥ 2, and `divmod` does not
care whether the divisor has factors.

Encoding 1 KiB of random bytes, one radix per row:

| radix | prime? | encode | chars | chars/byte |
|------:|:------:|-------:|------:|-----------:|
| 53 | yes | 1.040 ms | 1 431 | 1.397 |
| 54 | no | 1.011 ms | 1 424 | 1.391 |
| 55 | no | 1.008 ms | 1 417 | 1.384 |
| 56 | no | 1.000 ms | 1 411 | 1.378 |
| 57 | no | 1.024 ms | 1 405 | 1.372 |
| 58 | no | 0.991 ms | 1 399 | 1.366 |
| 59 | yes | 1.001 ms | 1 393 | 1.360 |
| 60 | no | 1.023 ms | 1 387 | 1.354 |
| 61 | yes | 1.024 ms | 1 382 | 1.350 |
| 62 | no | 1.007 ms | 1 376 | 1.344 |
| 63 | no | 0.972 ms | 1 371 | 1.339 |
| 64 | no | **0.860 ms** | 1 366 | 1.334 |

Primes average 1.021 ms, non-primes 0.988 ms — the primes are marginally
*slower*, which is to say the difference is noise. Output length falls smoothly
with the radix and ignores primality entirely. Round-tripping 20 000 random
4-byte values through radix 57, 59 and 64 produced zero collisions each.

The one row that stands out is 64, about 14% faster than 63 despite producing
the same number of characters: CPython takes a shortcut on `divmod` by a power
of two. That is the only property in this table with teeth — and it is the same
property that lets real base64 skip the big integer altogether.

Both tables are produced by the scripts in `bench/`:

```
python3 bench/vs_base64.py     # base57 against base64, 16 B to 16 KiB
python3 bench/radix_sweep.py   # radix 53-64, prime and not
```

Absolute numbers will differ on your machine; the ratios are the point.
