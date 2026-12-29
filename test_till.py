import unittest

from till import receipt, subtotal

ITEMS = [("Tea", 250, 2), ("Cake", 325, 1)]


class TillTest(unittest.TestCase):
    def test_subtotal(self):
        self.assertEqual(subtotal(ITEMS), 825)

    def test_receipt(self):
        self.assertEqual(receipt(ITEMS), "Tea x2 500\nCake x1 325\nTotal 825")

    def test_discount_half_penny_goes_to_customer(self):
        # 10% of 825 is 82.5p: the customer gets the extra half penny off.
        self.assertEqual(
            receipt(ITEMS, discount=10),
            "Tea x2 500\nCake x1 325\nDiscount 83\nTotal 742",
        )

    def test_discount_rounds_to_nearest_penny(self):
        # 12.5% of 825 is 103.125p, so 103p comes off.
        self.assertEqual(
            receipt(ITEMS, discount=12.5),
            "Tea x2 500\nCake x1 325\nDiscount 103\nTotal 722",
        )

    def test_discount_outside_0_to_100_percent_is_refused(self):
        for discount in (100.5, 150, -0.5, -10):
            with self.subTest(discount=discount):
                with self.assertRaises(ValueError):
                    receipt(ITEMS, discount=discount)

    def test_full_discount_makes_the_bill_free(self):
        self.assertEqual(
            receipt(ITEMS, discount=100),
            "Tea x2 500\nCake x1 325\nDiscount 825\nTotal 0",
        )


if __name__ == "__main__":
    unittest.main()
