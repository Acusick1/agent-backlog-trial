"""Receipts for a small shop. Prices are in pence."""

from collections import deque


def subtotal(items):
    """Total price of (name, price, quantity) items."""
    return sum(price * quantity for _, price, quantity in items)


def receipt(items):
    """The receipt as text, one line per item and then the total."""
    lines = [f"{name} x{quantity} {price * quantity}" for name, price, quantity in items]
    return "\n".join([*lines, f"Total {subtotal(items)}"])


def change(amount, coins):
    """The fewest coins that make up amount, largest first.

    Works for any set of coins, not only ones where taking the largest coin
    each time is enough: change(6, [1, 3, 4]) is [3, 3]. Raises ValueError
    when no combination of the coins makes amount, or a coin is not worth
    at least 1.
    """
    if any(coin < 1 for coin in coins):
        raise ValueError(f"every coin must be worth at least 1, got {sorted(coins)}")
    # Breadth-first over what is left to pay: the first time nothing is left,
    # it took the fewest coins. See docs/adr/0001-change-by-breadth-first-search.md.
    paid_from = {amount: None}
    queue = deque([amount])
    while queue:
        left = queue.popleft()
        if left == 0:
            return _coins_used(paid_from)
        for coin in coins:
            rest = left - coin
            if rest >= 0 and rest not in paid_from:
                paid_from[rest] = left
                queue.append(rest)
    raise ValueError(f"cannot make {amount} from coins {sorted(coins)}")


def _coins_used(paid_from):
    coins = []
    left = 0
    while paid_from[left] is not None:
        coins.append(paid_from[left] - left)
        left = paid_from[left]
    return sorted(coins, reverse=True)
