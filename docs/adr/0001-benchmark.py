"""Times change() against two bottom-up DPs. See 0001-change-by-breadth-first-search.md.

Run with: python3 docs/adr/0001-benchmark.py
"""

import platform
import random
import sys
import timeit
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from till import change  # noqa: E402

CASES = [
    ([1, 2, 5, 10, 20, 50, 100, 200], 9_999),
    ([1, 3, 4], 10_000),
    ([7, 13, 29, 31], 9_998),
    ([2, 4], 9_999),
    (list(range(1, 21)), 10_000),
]


def dp_by_amount(amount, coins):
    """Bottom-up DP with the amount in the outer loop."""
    fewest = [0] + [None] * amount
    last_coin = [0] * (amount + 1)
    for subtotal in range(1, amount + 1):
        for coin in coins:
            if coin > subtotal or fewest[subtotal - coin] is None:
                continue
            count = fewest[subtotal - coin] + 1
            if fewest[subtotal] is None or count < fewest[subtotal]:
                fewest[subtotal], last_coin[subtotal] = count, coin
    if fewest[amount] is None:
        raise ValueError(f"cannot make {amount}")
    return _walk_back(amount, last_coin)


def dp_by_coin(amount, coins):
    """Bottom-up DP with the coin in the outer loop."""
    unreachable = amount + 1
    fewest = [0] + [unreachable] * amount
    last_coin = [0] * (amount + 1)
    for coin in set(coins):
        for subtotal in range(coin, amount + 1):
            count = fewest[subtotal - coin] + 1
            if count < fewest[subtotal]:
                fewest[subtotal], last_coin[subtotal] = count, coin
    if fewest[amount] == unreachable:
        raise ValueError(f"cannot make {amount}")
    return _walk_back(amount, last_coin)


def _walk_back(amount, last_coin):
    """The coins a DP chose, largest first."""
    coins = []
    while amount:
        coins.append(last_coin[amount])
        amount -= last_coin[amount]
    return sorted(coins, reverse=True)


def _coins_or_none(approach, amount, coins):
    try:
        return approach(amount, coins)
    except ValueError:
        return None


def _coin_count(approach, amount, coins):
    """How many coins approach gives, or None when it cannot make amount."""
    given = _coins_or_none(approach, amount, coins)
    return None if given is None else len(given)


def _best_ms(approach, amount, coins):
    """Best of 3 runs of 5 calls, in milliseconds per call."""
    runs = timeit.repeat(lambda: _coins_or_none(approach, amount, coins), number=5, repeat=3)
    return min(runs) / 5 * 1000


def check_random_agreement(trials=3_000, seed=31):
    """change() gives as few coins as a DP, and only coins it was given that add up."""
    rng = random.Random(seed)
    for _ in range(trials):
        coins = [rng.randint(1, 39) for _ in range(rng.randint(1, 5))]
        amount = rng.randint(0, 500)
        given = _coins_or_none(change, amount, coins)
        assert _coin_count(dp_by_coin, amount, coins) == _coin_count(change, amount, coins), (amount, coins)
        if given is not None:
            assert sum(given) == amount and set(given) <= set(coins), (amount, coins, given)
            assert given == sorted(given, reverse=True), (amount, coins, given)
    print(f"change() agreed with the DP on {trials:,} random coin sets and amounts")


def main():
    approaches = [dp_by_amount, dp_by_coin, change]
    check_random_agreement()
    print(f"CPython {platform.python_version()} on {platform.machine()}")
    print("coins | amount | " + " | ".join(a.__name__ for a in approaches) + " (ms)")
    for coins, amount in CASES:
        counts = {_coin_count(a, amount, coins) for a in approaches}
        assert len(counts) == 1, (amount, coins, counts)
        timings = " | ".join(f"{_best_ms(a, amount, coins):.2f}" for a in approaches)
        print(f"{coins} | {amount} | {timings}")


if __name__ == "__main__":
    main()
