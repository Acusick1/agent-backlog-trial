"""Receipts for a small shop. Prices are in pence."""

from collections import deque


def subtotal(items):
    """Total price of (name, price, quantity) items."""
    return sum(price * quantity for _, price, quantity in items)


def receipt(items):
    """The receipt as text: one line per item, then the total, then how many items were bought."""
    lines = [f"{name} x{quantity} {price * quantity}" for name, price, quantity in items]
    count = sum(quantity for _, _, quantity in items)
    count_line = f"{count} item" if count == 1 else f"{count} items"
    return "\n".join([*lines, f"Total {subtotal(items)}", count_line])


def split(items, people):
    """What each of `people` pays for the items, in pence.

    Odd pennies go to the first people, a penny each, so the shop collects the whole bill.
    """
    if people < 1:
        raise ValueError(f"a bill is split between at least 1 person, not {people}")
    share, odd_pennies = divmod(subtotal(items), people)
    return [share + 1] * odd_pennies + [share] * (people - odd_pennies)


def change(amount, coins):
    """The fewest coins that make up amount, largest first.

    Works for any set of coins, not only ones where taking the largest coin
    each time is enough: change(6, [1, 3, 4]) is [3, 3]. Raises ValueError
    when amount is negative, when no combination of the coins makes it, or
    when a coin is not worth at least 1.
    """
    coins = sorted(set(coins))
    if amount < 0:
        raise ValueError(f"amount must not be negative, got {amount}")
    if coins and coins[0] < 1:
        raise ValueError(f"every coin must be worth at least 1, got {coins}")
    # Breadth-first over what is left to pay: the first time nothing is left,
    # it took the fewest coins. See docs/adr/0001-change-by-breadth-first-search.md.
    paid_down_from = {amount: None}
    queue = deque([amount])
    while queue:
        left = queue.popleft()
        if left == 0:
            return _coins_used(paid_down_from)
        for coin in coins:
            rest = left - coin
            if rest >= 0 and rest not in paid_down_from:
                paid_down_from[rest] = left
                queue.append(rest)
    raise ValueError(f"cannot make {amount} from coins {coins}")


def _coins_used(paid_down_from):
    """The coins paid on the way from the amount down to 0, largest first."""
    coins = []
    left = 0
    while paid_down_from[left] is not None:
        coins.append(paid_down_from[left] - left)
        left = paid_down_from[left]
    return sorted(coins, reverse=True)
