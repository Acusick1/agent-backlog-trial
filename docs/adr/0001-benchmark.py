"""Times change() against two bottom-up DPs. See 0001-change-by-breadth-first-search.md.

Run with: python3 docs/adr/0001-benchmark.py
"""
import platform
import sys
import timeit
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from till import change

def dp_by_amount(amount, coins):
    best = [0] + [None] * amount
    last = [0] * (amount + 1)
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and best[a - coin] is not None and (best[a] is None or best[a - coin] + 1 < best[a]):
                best[a], last[a] = best[a - coin] + 1, coin
    if best[amount] is None:
        raise ValueError
    out = []
    while amount:
        out.append(last[amount]); amount -= last[amount]
    return sorted(out, reverse=True)

def dp_by_coin(amount, coins):
    inf = amount + 1
    best = [0] + [inf] * amount
    last = [0] * (amount + 1)
    for coin in set(coins):
        for a in range(coin, amount + 1):
            if best[a - coin] + 1 < best[a]:
                best[a], last[a] = best[a - coin] + 1, coin
    if best[amount] > amount:
        raise ValueError
    out = []
    while amount:
        out.append(last[amount]); amount -= last[amount]
    return sorted(out, reverse=True)

def run(f, a, c):
    try: return f(a, c)
    except ValueError: return None

print(platform.python_version(), platform.machine())
for c, a in [([1,2,5,10,20,50,100,200], 9999), ([1,3,4], 10000), ([7,13,29,31], 9998), ([2,4], 9999), (list(range(1,21)), 10000)]:
    res = [run(f, a, c) for f in (dp_by_amount, dp_by_coin, change)]
    assert len({None if r is None else len(r) for r in res}) == 1
    ts = [min(timeit.repeat(lambda f=f: run(f, a, c), number=5, repeat=3)) / 5 * 1000 for f in (dp_by_amount, dp_by_coin, change)]
    print(c if len(c) < 5 else f"{c[0]}..{c[-1]}", a, "  ".join(f"{t:.2f}" for t in ts))
