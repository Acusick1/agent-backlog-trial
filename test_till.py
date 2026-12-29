import unittest

from till import receipt, split, subtotal

ITEMS = [("Tea", 250, 2), ("Cake", 325, 1)]


class TillTest(unittest.TestCase):
    def test_subtotal(self):
        self.assertEqual(subtotal(ITEMS), 825)

    def test_receipt(self):
        self.assertEqual(receipt(ITEMS), "Tea x2 500\nCake x1 325\nTotal 825\n3 items")

    def test_receipt_counts_a_single_item(self):
        self.assertEqual(receipt([("Cake", 325, 1)]), "Cake x1 325\nTotal 325\n1 item")

    def test_split_an_even_bill(self):
        self.assertEqual(split(ITEMS, 3), [275, 275, 275])

    def test_split_odd_pennies_go_to_the_first_people(self):
        # 825p between 2: the shop collects the full bill (OPT-30, option 1).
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


if __name__ == "__main__":
    unittest.main()
