# Give change by breadth-first search over what is left to pay

`change(amount, coins)` must return the fewest coins for any set of coins, not just British ones. Taking the largest coin that fits each time is wrong for some sets: for 6 from 1, 3 and 4 it gives 4, 1, 1 instead of 3, 3. So we search.

Shops run this on slow tills, so we measured two exact approaches on amounts up to 10,000 before choosing:

- **Dynamic programming, bottom up**: for every amount from 1 to the target, the fewest coins that make it.
- **Breadth-first search**: starting from the amount, pay one coin at a time, visiting each remainder once. The first time nothing is left, it took the fewest coins.

Each figure is the best of 3 runs of 5 calls. CPython 3.12.4, Apple Silicon Mac, 29 December 2026:

| Coins | Amount | Coins given | DP (ms) | BFS (ms) |
| --- | --- | --- | --- | --- |
| British, 1p to £2 | 9,999 | 56 | 2.10 | 1.99 |
| 1, 3, 4 | 10,000 | 2,500 | 1.29 | 0.98 |
| 7, 13, 29, 31 | 9,998 | 324 | 1.28 | 1.14 |
| 2, 4 | 9,999 | cannot be made | 0.82 | 0.35 |
| 1 to 20 | 10,000 | 500 | 4.55 | 4.22 |

The two agreed on 300 random coin sets and amounts. BFS was faster in every case, by 5–25%, and more than twice as fast when the amount cannot be made, because it only visits the remainders the coins can actually reach. Both take time proportional to amount × number of coins at worst, and both are a few milliseconds at 10,000. So we chose BFS.

## Considered options

- **Largest coin first** (greedy): fastest, but wrong for coin sets like 1, 3, 4. Rejected.
- **Top-down recursion with memoisation**: also exact, but at 10,000 it goes deeper than CPython's default recursion limit of 1,000. Rejected without measuring.
