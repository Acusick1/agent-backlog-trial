import unittest

from till import receipt, subtotal

ITEMS = [("Tea", 250, 2), ("Cake", 325, 1)]


class TillTest(unittest.TestCase):
    def test_subtotal(self):
        self.assertEqual(subtotal(ITEMS), 825)

    def test_receipt(self):
        self.assertEqual(receipt(ITEMS), "Tea x2 500\nCake x1 325\nTotal 825\n3 items")

    def test_receipt_counts_a_single_item(self):
        self.assertEqual(receipt([("Cake", 325, 1)]), "Cake x1 325\nTotal 325\n1 item")


if __name__ == "__main__":
    unittest.main()
