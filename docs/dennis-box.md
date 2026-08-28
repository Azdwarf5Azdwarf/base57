# Dennis box

57 = 3 × 19. A 57-box is three exact 19-packs. Full boxes leave nothing.
Only the last scrap can leave a remainder modulo 19.

True base 57:

```
n ≡ last_digit  (mod 19)
```

Default codec here is **radix 59**. Then last digit is n mod 59, and

```
59 ≡ 2 (mod 19)
n ≡ d0 + d1·2 + d2·4 + …  (mod 19)
```

So use `phase19(data)` after decode, or `encode(..., radix=57)` if you want
the last symbol to *be* the scrap.

`phase19 == 1` can mean “one tick to 12” as a private convention only.
Encoding is still just encoding. Not a clock. Not base64. Not security.
