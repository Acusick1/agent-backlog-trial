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
