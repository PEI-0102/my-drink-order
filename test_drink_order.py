import unittest

import drink_order as d


class DrinkOrderTest(unittest.TestCase):
    def test_subtotal(self):
        self.assertEqual(d.calc_subtotal(d.ORDER), 250)

    def test_discount_reached(self):
        self.assertEqual(d.apply_discount(200), 180)

    def test_discount_not_reached(self):
        self.assertEqual(d.apply_discount(199), 199)

    def test_delivery_fee(self):
        self.assertEqual(d.delivery_fee(3), 30)
        self.assertEqual(d.delivery_fee(5), 60)

    def test_total(self):
        self.assertEqual(d.calc_total(d.ORDER, 2), 255)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            d.delivery_fee(-5)
        with self.assertRaises(ValueError):
            d.calc_total([("紅茶", 30, 0)], 2)


if __name__ == "__main__":
    unittest.main()
