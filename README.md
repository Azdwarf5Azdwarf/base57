base64; the most used fast encoder for URL is 9 above;
base57; I'm just gonna jump down 9 numbers guys don't mind me;

Turns out "prime-57" beats plain 57 — 57 = 3×19 (not prime), so the default
**radix** in `base57.py` is **59** (prime), padded with `-` and `_` for URL-safety.
Same trick as base58 (Bitcoin addresses): treat the whole byte string as a big
integer, repeatedly `divmod` by the radix, and keep leading zero bytes.

```python
from base57 import encode, decode, phase19

encode(b"hello world")            # -> 'NQJxuMD49iYwDi2'
decode("NQJxuMD49iYwDi2")         # -> b'hello world'
encode(b"hello world", radix=57)  # no '-' / '_'
phase19(b"hello world")           # 1  (n mod 19; optional tag, not a clock)
```

`phase19` is leftover after packing into 19s. In **radix 57** that leftover is
also determined by the last symbol (Dennis box). It is not time and not security.

This is not base64. base64 packs 6-bit chunks (3 bytes → 4 chars). This repo
divides one integer by 59. Same job family (bytes → text for a URL), different machine.

See `docs/dennis-box.md` and `docs/e1mnb9.md`.

Run `python3 base57.py` for a quick self-check + demo.
