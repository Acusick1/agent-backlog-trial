import unittest

from till import average_price, change, most_expensive, receipt, split, subtotal

ITEMS = [("Tea", 250, 2), ("Cake", 325, 1)]
BRITISH_COINS = [1, 2, 5, 10, 20, 50, 100, 200]


class TillTest(unittest.TestCase):
    def test_subtotal(self):
        self.assertEqual(subtotal(ITEMS), 825)

    def test_receipt(self):
        self.assertEqual(receipt(ITEMS), "Tea x2 500\nCake x1 325\nTotal 825\n3 items\nAverage 275")

    def test_receipt_ends_with_the_average_price_per_item(self):
        # 575p for 2 items is 287.5p, which rounds up.
        self.assertEqual(
            receipt([("Tea", 250, 1), ("Cake", 325, 1)]),
            "Tea x1 250\nCake x1 325\nTotal 575\n2 items\nAverage 288",
        )

    def test_an_empty_receipt_has_no_average_line(self):
        self.assertEqual(receipt([]), "Total 0\n0 items")

    def test_a_receipt_where_nothing_was_bought_has_no_average_line(self):
        self.assertEqual(receipt([("Tea", 250, 0)]), "Tea x0 0\nTotal 0\n0 items")

    def test_receipt_counts_a_single_item(self):
        self.assertEqual(receipt([("Cake", 325, 1)]), "Cake x1 325\nTotal 325\n1 item\nAverage 325")

    def test_subtotal_refuses_a_negative_quantity_naming_the_item(self):
        with self.assertRaisesRegex(ValueError, "Cake"):
            subtotal([("Tea", 250, 2), ("Cake", 325, -1)])

    def test_subtotal_items_can_be_any_iterable(self):
        self.assertEqual(subtotal(item for item in ITEMS), 825)

    def test_receipt_refuses_a_negative_quantity_naming_the_item(self):
        with self.assertRaisesRegex(ValueError, "Cake"):
            receipt([("Tea", 250, 2), ("Cake", 325, -1)])

    def test_a_quantity_of_zero_is_fine(self):
        items = [("Tea", 250, 0), ("Cake", 325, 1)]
        self.assertEqual(subtotal(items), 325)
        self.assertEqual(receipt(items), "Tea x0 0\nCake x1 325\nTotal 325\n1 item\nAverage 325")

    def test_subtotal_refuses_a_negative_price_naming_the_item(self):
        with self.assertRaisesRegex(ValueError, "Cake"):
            subtotal([("Tea", 250, 2), ("Cake", -325, 1)])

    def test_receipt_refuses_a_negative_price_naming_the_item(self):
        with self.assertRaisesRegex(ValueError, "Cake"):
            receipt([("Tea", 250, 2), ("Cake", -325, 1)])

    def test_subtotal_refuses_an_empty_name(self):
        with self.assertRaisesRegex(ValueError, "name is missing"):
            subtotal([("Tea", 250, 2), ("", 325, 1)])

    def test_subtotal_refuses_a_name_of_only_spaces(self):
        with self.assertRaisesRegex(ValueError, "name is missing"):
            subtotal([("Tea", 250, 2), ("   ", 325, 1)])

    def test_receipt_refuses_an_empty_name(self):
        with self.assertRaisesRegex(ValueError, "name is missing"):
            receipt([("Tea", 250, 2), ("", 325, 1)])

    def test_receipt_refuses_a_name_of_only_spaces(self):
        with self.assertRaisesRegex(ValueError, "name is missing"):
            receipt([("Tea", 250, 2), ("   ", 325, 1)])

    def test_a_price_of_zero_is_fine(self):
        items = [("Tea", 0, 2), ("Cake", 325, 1)]
        self.assertEqual(subtotal(items), 325)
        self.assertEqual(receipt(items), "Tea x2 0\nCake x1 325\nTotal 325\n3 items\nAverage 108")

    def test_split_an_even_bill(self):
        self.assertEqual(split(ITEMS, 3), [275, 275, 275])

    def test_split_odd_pennies_go_to_the_first_people(self):
        # 825p between 2: the first person pays the odd penny, so the shop collects the full bill.
        self.assertEqual(split(ITEMS, 2), [413, 412])

    def test_split_several_odd_pennies(self):
        # 1000p/3, 101p/4 and 103p/4 leave 1p, 1p and 3p over.
        self.assertEqual(split([("Pie", 100, 10)], 3), [334, 333, 333])
        self.assertEqual(split([("Bun", 101, 1)], 4), [26, 25, 25, 25])
        self.assertEqual(split([("Bun", 103, 1)], 4), [26, 26, 26, 25])

    def test_split_refuses_fewer_than_one_person(self):
        for people in (0, -2):
            with self.subTest(people=people), self.assertRaises(ValueError):
                split(ITEMS, people)

    def test_discount_half_penny_goes_to_customer(self):
        # 10% of 825 is 82.5p: the customer gets the extra half penny off.
        self.assertEqual(
            receipt(ITEMS, discount=10),
            "Tea x2 500\nCake x1 325\nDiscount 83\nTotal 742\n3 items\nAverage 275",
        )

    def test_discount_rounds_to_nearest_penny(self):
        # 12.5% of 825 is 103.125p, so 103p comes off.
        self.assertEqual(
            receipt(ITEMS, discount=12.5),
            "Tea x2 500\nCake x1 325\nDiscount 103\nTotal 722\n3 items\nAverage 275",
        )

    def test_discount_outside_0_to_100_percent_is_refused(self):
        for discount in (100.5, 150, -0.5, -10):
            with self.subTest(discount=discount):
                with self.assertRaises(ValueError):
                    receipt(ITEMS, discount=discount)

    def test_full_discount_makes_the_bill_free(self):
        self.assertEqual(
            receipt(ITEMS, discount=100),
            "Tea x2 500\nCake x1 325\nDiscount 825\nTotal 0\n3 items\nAverage 275",
        )


class MostExpensiveTest(unittest.TestCase):
    def test_the_item_with_the_highest_unit_price(self):
        # Tea costs more in all (500p) but Cake has the higher unit price.
        self.assertEqual(most_expensive(ITEMS), ("Cake", 325, 1))

    def test_a_tie_goes_to_the_item_added_first(self):
        items = [("Tea", 250, 2), ("Scone", 325, 1), ("Cake", 325, 3)]
        self.assertEqual(most_expensive(items), ("Scone", 325, 1))

    def test_an_empty_receipt_has_no_most_expensive_item(self):
        self.assertIsNone(most_expensive([]))


class AveragePriceTest(unittest.TestCase):
    def test_average_counts_quantities(self):
        # 825p for 3 items (2 Tea, 1 Cake), not 2 lines.
        self.assertEqual(average_price(ITEMS), 275)

    def test_average_rounds_half_a_penny_up(self):
        # 575p for 2 items is 287.5p.
        self.assertEqual(average_price([("Tea", 250, 1), ("Cake", 325, 1)]), 288)

    def test_average_rounds_to_the_nearest_penny(self):
        # 302p for 3 items is 100.67p, and 301p for 3 is 100.33p.
        self.assertEqual(average_price([("Bun", 100, 1), ("Pie", 101, 2)]), 101)
        self.assertEqual(average_price([("Bun", 100, 2), ("Pie", 101, 1)]), 100)

    def test_an_empty_receipt_averages_0(self):
        self.assertEqual(average_price([]), 0)

    def test_a_receipt_where_nothing_was_bought_averages_0(self):
        self.assertEqual(average_price([("Tea", 250, 0)]), 0)

    def test_average_refuses_a_negative_quantity_naming_the_item(self):
        # The quantities add up to 0, so nothing seems bought, but Cake is still wrong.
        with self.assertRaisesRegex(ValueError, "Cake"):
            average_price([("Tea", 250, 1), ("Cake", 325, -1)])


class ChangeTest(unittest.TestCase):
    def test_fewest_coins_when_largest_first_would_use_more(self):
        self.assertEqual(change(6, [1, 3, 4]), [3, 3])

    def test_british_coins_largest_first(self):
        self.assertEqual(
            change(388, BRITISH_COINS), [200, 100, 50, 20, 10, 5, 2, 1]
        )

    def test_order_of_coins_given_does_not_matter(self):
        self.assertEqual(change(388, BRITISH_COINS[::-1]), change(388, BRITISH_COINS))

    def test_nothing_owed_needs_no_coins(self):
        self.assertEqual(change(0, BRITISH_COINS), [])

    def test_amount_the_coins_cannot_make(self):
        with self.assertRaises(ValueError):
            change(7, [2, 4])

    def test_amount_up_to_ten_thousand(self):
        self.assertEqual(change(10_000, [1, 3, 4]), [4] * 2500)

    def test_coins_must_be_worth_something(self):
        for bad in (0, -1):
            with self.subTest(coin=bad), self.assertRaises(ValueError):
                change(8, [2, bad])

    def test_coins_can_be_any_iterable(self):
        self.assertEqual(change(6, (coin for coin in [1, 3, 4])), [3, 3])

    def test_no_coins_are_refused_even_when_nothing_is_owed(self):
        with self.assertRaisesRegex(ValueError, "no coins were given"):
            change(0, [])

    def test_no_coins_are_refused_when_something_is_owed(self):
        with self.assertRaisesRegex(ValueError, "no coins were given"):
            change(5, [])

    def test_negative_amount_is_refused(self):
        with self.assertRaisesRegex(ValueError, "amount"):
            change(-5, BRITISH_COINS)


if __name__ == "__main__":
    unittest.main()
