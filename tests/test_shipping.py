import unittest
from src.shipping import quote


class ShippingTests(unittest.TestCase):
    def test_first_kilo(self):
        self.assertEqual(quote(1000), 500)

    def test_next_kilo(self):
        self.assertEqual(quote(1001), 625)

    def test_express(self):
        self.assertEqual(quote(1000, express=True), 900)

    def test_invalid_weight(self):
        for grams in (0, -1, 30001, 1.1, True):
            with self.subTest(grams=grams), self.assertRaises(ValueError):
                quote(grams)
