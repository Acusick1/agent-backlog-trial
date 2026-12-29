import unittest

from till import receipt, split, subtotal

ITEMS = [("Tea", 250, 2), ("Cake", 325, 1)]


class TillTest(unittest.TestCase):
    def test_subtotal(self):
        self.assertEqual(subtotal(ITEMS), 825)

    def test_receipt(self):
        self.assertEqual(receipt(ITEMS), "Tea x2 500\nCake x1 325\nTotal 825")

    def test_split_an_even_bill(self):
        self.assertEqual(split(ITEMS, 3), [275, 275, 275])

    def test_split_refuses_odd_pennies_until_the_shop_chooses_a_rule(self):
        with self.assertRaises(ValueError):
            split(ITEMS, 2)


if __name__ == "__main__":
    unittest.main()
