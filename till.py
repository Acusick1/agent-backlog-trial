"""Receipts for a small shop. Prices are in pence."""

import math
from fractions import Fraction


def subtotal(items):
    """Total price of (name, price, quantity) items."""
    return sum(price * quantity for _, price, quantity in items)


def receipt(items, discount=None):
    """The receipt as text: one line per item, then the total, then how many items were bought.

    With a percentage ``discount``, a Discount line shows the pence taken off
    before the reduced total. A discount below 0% or above 100% is refused.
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
    count = sum(quantity for _, _, quantity in items)
    count_line = f"{count} item" if count == 1 else f"{count} items"
    return "\n".join([*lines, f"Total {total}", count_line])
