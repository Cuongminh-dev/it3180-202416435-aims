import unittest

from aims.cart import Cart
from aims.dvd import DigitalVideoDisc


class TestCart(unittest.TestCase):

    def test_add_dvd_until_full(self):
        cart = Cart()

        for i in range(1, 21):
            self.assertTrue(
                cart.add_dvd(DigitalVideoDisc(f"DVD {i}"))
            )

        self.assertFalse(
            cart.add_dvd(DigitalVideoDisc("DVD 21"))
        )

        self.assertEqual(len(cart.items), 20)

    def test_discount_20_percent(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("DVD A", cost=100))
        self.assertAlmostEqual(
            cart.total_cost_with_discount(20), 80
        )

    def test_discount_over_100(self):
        cart = Cart()
        with self.assertRaises(ValueError):
            cart.total_cost_with_discount(150)

    def test_discount_negative(self):
        cart = Cart()
        with self.assertRaises(ValueError):
            cart.total_cost_with_discount(-10)
    def test_sort_by_title(self):
        cart = Cart()

        cart.add_dvd(DigitalVideoDisc("Star Wars"))
        cart.add_dvd(DigitalVideoDisc("Aladdin"))
        cart.add_dvd(DigitalVideoDisc("The Lion King"))

        cart.sort_by_title()

        self.assertEqual(
            [dvd.title for dvd in cart.items],
            ["Aladdin", "Star Wars", "The Lion King"]
        )

    def test_sort_by_cost(self):
        cart = Cart()

        cart.add_dvd(DigitalVideoDisc("DVD A", cost=30))
        cart.add_dvd(DigitalVideoDisc("DVD B", cost=10))
        cart.add_dvd(DigitalVideoDisc("DVD C", cost=20))

        cart.sort_by_cost()

        self.assertEqual(
            [dvd.cost for dvd in cart.items],
            [10, 20, 30]
        )
if __name__ == "__main__":
    unittest.main()