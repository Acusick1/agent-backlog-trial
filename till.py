"""Receipts for a small shop. Prices are in pence."""

import math
from collections import deque
from fractions import Fraction


def subtotal(items):
    """Total price of (name, price, quantity) items.

    Raises ValueError naming the item when a price or quantity is negative,
    and saying the name is missing when it is empty or only spaces.
    """
    total = 0
    for name, price, quantity in items:
        if not name.strip():
            raise ValueError(f"name is missing for an item priced {price}, got {name!r}")
        if quantity < 0:
            raise ValueError(f"quantity of {name} must not be negative, got {quantity}")
        if price < 0:
            raise ValueError(f"price of {name} must not be negative, got {price}")
        total += price * quantity
    return total


def receipt(items, discount=None):
    """The receipt as text: item lines, total, items bought, average price.

    The Average line is average_price of the items, before any discount. It
    is left out when nothing was bought, as on an empty receipt. With a
    percentage ``discount``, a Discount line shows the pence taken off before
    the reduced total. A discount below 0% or above 100% is refused, and so
    is a negative price or quantity, with a ValueError naming the item.
    An item whose name is empty or only spaces is refused too.
    """
    if discount is not None and not 0 <= discount <= 100:
        raise ValueError(f"discount must be between 0 and 100 percent, not {discount}")
    lines = [f"{name} x{quantity} {price * quantity}" for name, price, quantity in items]
    total = subtotal(items)
    if discount:
        # Exact arithmetic, rounding half a penny up: the customer's favour.
        taken_off = math.floor(total * Fraction(str(discount)) / 100 + Fraction(1, 2))
        lines.append(f"Discount {taken_off}")
        total -= taken_off
    count = _items_bought(items)
    count_line = f"{count} item" if count == 1 else f"{count} items"
    lines += [f"Total {total}", count_line]
    if count:
        lines.append(f"Average {average_price(items)}")
    return "\n".join(lines)


def most_expensive(items):
    """The (name, price, quantity) item with the highest unit price.

    When items tie, the one added first wins. An empty receipt gives None.
    """
    return max(items, key=_unit_price, default=None)


def _unit_price(item):
    _, price, _ = item
    return price


def average_price(items):
    """The average price per item bought, in pence, counting quantities.

    Rounded to the nearest penny, with half a penny rounded up. An empty
    receipt, or one where nothing was bought, gives 0. A negative price or
    quantity is refused with a ValueError naming the item, and so is an item
    whose name is empty or only spaces.
    """
    items = list(items)
    total = subtotal(items)
    count = _items_bought(items)
    if not count:
        return 0
    # Whole-number arithmetic: adding half the count before dividing rounds half up.
    return (2 * total + count) // (2 * count)


def _items_bought(items):
    return sum(quantity for _, _, quantity in items)


def split(items, people):
    """What each of people pays for the items, in pence.

    Odd pennies go to the first people, a penny each, so the shop collects the whole bill.
    """
    if people < 1:
        raise ValueError(f"people must be at least 1, got {people}")
    share, odd_pennies = divmod(subtotal(items), people)
    return [share + 1] * odd_pennies + [share] * (people - odd_pennies)


def change(amount, coins):
    """The fewest coins that make up amount, largest first.

    Works for any set of coins, not only ones where taking the largest coin
    each time is enough: change(6, [1, 3, 4]) is [3, 3]. Raises ValueError
    when amount is negative, when no combination of the coins makes it, or
    when a coin is not worth at least 1. Giving no coins at all is refused
    too, even for an amount of 0.
    """
    coins = sorted(set(coins))
    if not coins:
        raise ValueError("no coins were given to make change from")
    if amount < 0:
        raise ValueError(f"amount must not be negative, got {amount}")
    if coins[0] < 1:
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
