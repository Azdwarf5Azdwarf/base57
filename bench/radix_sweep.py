"""Sweeping radix 53-64 to see whether primality buys anything. It does not."""
import os, time
ALPH = "23456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz-_+*!~()"

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5)+1))

def enc(data, base):
    n = int.from_bytes(data, "big"); out = []
    while n > 0:
        n, r = divmod(n, base); out.append(ALPH[r])
    return "".join(reversed(out))

def timeit(base, data, budget=0.4):
    n, t0 = 0, time.perf_counter()
    while time.perf_counter() - t0 < budget:
        enc(data, base); n += 1
    return (time.perf_counter() - t0) / n

data = os.urandom(1024)
print(f"{'radix':>5} {'prim?':>6} {'enc (ms)':>9} {'tecken':>7} {'per byte':>9}")
print("-"*42)
rows = []
for b in range(53, 65):
    t = timeit(b, data); L = len(enc(data, b))
    rows.append((b, is_prime(b), t, L))
    print(f"{b:>5} {'JA' if is_prime(b) else 'nej':>6} {t*1e3:>9.3f} {L:>7} {L/len(data):>9.3f}")

pr = [r[2] for r in rows if r[1]]; np_ = [r[2] for r in rows if not r[1]]
print(f"\nsnitt prim   : {sum(pr)/len(pr)*1e3:.3f} ms  (n={len(pr)})")
print(f"snitt icke-prim: {sum(np_)/len(np_)*1e3:.3f} ms  (n={len(np_)})")

# kollisions-/injektivitetskoll: ar nagon radix "samre" pa att bevara data?
import random
for b in (57, 59, 64):
    seen = {}
    bad = 0
    for _ in range(20000):
        d = os.urandom(4)
        e = enc(d, b)
        if seen.setdefault(e, d) != d: bad += 1
    print(f"radix {b}: {bad} kollisioner pa 20000 slumpade 4-bytesvarden")
