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
