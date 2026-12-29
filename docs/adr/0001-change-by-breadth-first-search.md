# Give change by breadth-first search over what is left to pay

`change(amount, coins)` must return the fewest coins for any set of coins, not just British ones. Taking the largest coin that fits each time is wrong for some sets: for 6 from 1, 3 and 4 it gives 4, 1, 1 instead of 3, 3. So we search.

Shops run this on slow tills, so we measured exact approaches on amounts up to 10,000 before choosing:

- **Dynamic programming, bottom up**: for every amount from 1 to the target, the fewest coins that make it. We timed two loop orders: amount on the outside, and coin on the outside.
- **Breadth-first search**: starting from the amount, pay one coin at a time, visiting each remainder once. The first time nothing is left, it took the fewest coins.

The code we timed is in [`0001-benchmark.py`](0001-benchmark.py); run it with `python3 docs/adr/0001-benchmark.py`. Each figure is the best of 3 runs of 5 calls. CPython 3.12.4, Apple Silicon Mac, 29 December 2026:

| Coins | Amount | Coins given | DP, by amount (ms) | DP, by coin (ms) | BFS (ms) |
| --- | --- | --- | --- | --- | --- |
| British, 1p to £2 | 9,999 | 56 | 2.70 | 1.96 | 1.82 |
| 1, 3, 4 | 10,000 | 2,500 | 1.22 | 0.93 | 0.90 |
| 7, 13, 29, 31 | 9,998 | 324 | 1.47 | 0.89 | 1.02 |
| 2, 4 | 9,999 | cannot be made | 0.61 | 0.54 | 0.34 |
| 1 to 20 | 10,000 | 500 | 6.66 | 5.69 | 3.97 |

All three agreed on these cases. The script also checks that BFS gives as few coins as the DP on 3,000 random coin sets and amounts. The coin-outer DP is the one to beat. Against it, BFS was about a third faster on 2, 4 and on 1 to 20, and a few percent faster on British coins and on 1, 3, 4. On 7, 13, 29, 31 the DP was 13% faster. All take time proportional to amount × number of coins at worst, and all are a few milliseconds at 10,000. We chose BFS because it is never far behind and is well ahead when there are many coins or they share a factor.

Why BFS wins is narrower than it looks. Stopping at the first time nothing is left saves almost nothing for usual coin sets: for British coins at 9,999 it still visits all 10,000 remainders. It does skip remainders the coins cannot reach. When the coins share a factor, as 2 and 4 do, that is most of them, whether or not the amount can be made: 9,997 from 10, 15 and 25 visits only 1,999. The rest of the lead comes from doing less work per remainder in CPython.

BFS keeps a dict of up to amount + 1 remainders, which takes more memory than a DP's lists. That is fine at these sizes: 1,000,000 with British coins took about 190 ms.

These last two figures, the 1,999 remainders and the 190 ms, were measured separately and are not produced by the script.

## Considered options

- **Largest coin first** (greedy): fastest, but wrong for coin sets like 1, 3, 4. Rejected.
- **Top-down recursion with memoisation**: also exact, but whenever there is a 1p coin it goes as deep as the amount, past CPython's default recursion limit of 1,000. Rejected without measuring.
- **Bottom-up DP, coin on the outside**: exact and close in speed. It was slightly faster on one coin set, but much slower with many coins. Rejected.
- **Bottom-up DP, amount on the outside**: exact, but slowest in every case. Rejected.
