import unittest

from tools import lookup_order_status, lookup_customer


class ToolTests(unittest.TestCase):
    def test_known_order(self):
        result = lookup_order_status("A123")
        self.assertTrue(result["found"])
        self.assertEqual(result["status"], "Shipped")

    def test_unknown_order(self):
        result = lookup_order_status("UNKNOWN")
        self.assertFalse(result["found"])
        self.assertEqual(result["message"], "Order not found")

    def test_order_id_normalization(self):
        result = lookup_order_status(" a123 ")
        self.assertTrue(result["found"])

    def test_known_customer(self):
        result = lookup_customer("maya@example.com")
        self.assertTrue(result["found"])
        self.assertEqual(result["tier"], "Gold")


if __name__ == "__main__":
    unittest.main()
