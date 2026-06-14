import unittest
from order import OrderProcessor


class TestOrderProcessor(unittest.TestCase):

    def setUp(self):
        """
        Runs before every test.
        """
        self.processor = OrderProcessor()

    def test_calculate_total_without_discount(self):
        total = self.processor.calculate_total(500)

        self.assertEqual(total, 590)

    def test_calculate_total_with_discount(self):
        total = self.processor.calculate_total(1200)

        self.assertEqual(total, 1296)

    def test_free_shipping_true(self):
        self.assertTrue(
            self.processor.is_free_shipping(600)
        )

    def test_free_shipping_false(self):
        self.assertFalse(
            self.processor.is_free_shipping(300)
        )

    def test_order_confirmed(self):
        self.assertEqual(
            self.processor.get_order_status(True),
            "Confirmed"
        )

    def test_order_pending(self):
        self.assertEqual(
            self.processor.get_order_status(False),
            "Pending"
        )

    def test_negative_amount(self):

        with self.assertRaises(ValueError):
            self.processor.calculate_total(-100)




# run Command
# python -m unittest test_order_unittest.py