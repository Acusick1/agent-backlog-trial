"""Receipts for a small shop. Prices are in pence."""

import math
from fractions import Fraction


def subtotal(items):
    """Total price of (name, price, quantity) items."""
    return sum(price * quantity for _, price, quantity in items)


def receipt(items, discount=None):
    """The receipt as text, one line per item and then the total.

    With a percentage ``discount``, a Discount line shows the pence taken off
    before the reduced total.
    """
    lines = [f"{name} x{quantity} {price * quantity}" for name, price, quantity in items]
    total = subtotal(items)
    if discount:
        # Exact arithmetic, rounding half a penny up: the customer's favour.
        taken_off = math.floor(total * Fraction(str(discount)) / 100 + Fraction(1, 2))
        lines.append(f"Discount {taken_off}")
        total -= taken_off
    return "\n".join([*lines, f"Total {total}"])
