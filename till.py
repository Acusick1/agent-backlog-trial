"""Receipts for a small shop. Prices are in pence."""


def subtotal(items):
    """Total price of (name, price, quantity) items."""
    return sum(price * quantity for _, price, quantity in items)


def receipt(items):
    """The receipt as text, one line per item and then the total."""
    lines = [f"{name} x{quantity} {price * quantity}" for name, price, quantity in items]
    return "\n".join([*lines, f"Total {subtotal(items)}"])


def split(items, people):
    """What each of `people` pays for the items, in pence."""
    share, odd_pennies = divmod(subtotal(items), people)
    if odd_pennies:
        # The shop has yet to choose who covers odd pennies (OPT-30).
        raise ValueError(f"{subtotal(items)} does not split evenly between {people}")
    return [share] * people
