"""Receipts for a small shop. Prices are in pence."""


def subtotal(items):
    """Total price of (name, price, quantity) items."""
    return sum(price * quantity for _, price, quantity in items)


def receipt(items):
    """The receipt as text, one line per item and then the total."""
    lines = [f"{name} x{quantity} {price * quantity}" for name, price, quantity in items]
    return "\n".join([*lines, f"Total {subtotal(items)}"])


def split(items, people):
    """What each of `people` pays for the items, in pence.

    Odd pennies go to the first people, a penny each, so the shop collects the whole bill.
    """
    share, odd_pennies = divmod(subtotal(items), people)
    return [share + 1] * odd_pennies + [share] * (people - odd_pennies)
