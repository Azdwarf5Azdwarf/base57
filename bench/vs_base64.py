"""Timing base57 against base64. Reproduces the table in the README."""
import base64, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import base57

SIZES = [16, 64, 256, 1024, 4096, 16384]

def timeit(fn, arg, budget=0.35):
    n, t0 = 0, time.perf_counter()
    while time.perf_counter() - t0 < budget:
        fn(arg); n += 1
    return (time.perf_counter() - t0) / n

print(f"{'bytes':>7} | {'b64 enc':>9} {'b64 dec':>9} | {'b57 enc':>10} {'b57 dec':>10} | {'enc x':>7} {'dec x':>7} | {'b64 len':>7} {'b57 len':>7} {'storlek':>7}")
print("-"*105)
for size in SIZES:
    data = os.urandom(size)
    e64 = base64.urlsafe_b64encode(data); e57 = base57.encode(data)
    t64e = timeit(base64.urlsafe_b64encode, data)
    t64d = timeit(base64.urlsafe_b64decode, e64)
    t57e = timeit(base57.encode, data)
    t57d = timeit(base57.decode, e57)
    us = lambda t: f"{t*1e6:8.1f}u"
    print(f"{size:>7} | {us(t64e):>9} {us(t64d):>9} | {us(t57e):>10} {us(t57d):>10} | "
          f"{t57e/t64e:>6.0f}x {t57d/t64d:>6.0f}x | {len(e64):>7} {len(e57):>7} {len(e57)/len(e64):>6.2f}x")
