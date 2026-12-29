"""Receipts for a small shop. Prices are in pence."""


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
