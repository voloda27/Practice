import unittest

from services import ShopService


class TestCustomers(unittest.TestCase):
    def setUp(self):
        self.shop = ShopService()

    def test_add_customer(self):
        customer = self.shop.add_customer("Іван Петренко", "+380501112233")
        self.assertEqual(customer.id, 1)
        self.assertEqual(len(self.shop.customers), 1)

    def test_empty_name_rejected(self):
        with self.assertRaises(ValueError):
            self.shop.add_customer("  ", "+380501112233")
        self.assertEqual(self.shop.customers, [])

    def test_invalid_phone_rejected(self):
        with self.assertRaises(ValueError):
            self.shop.add_customer("Анна", "123")

    def test_duplicate_phone_rejected(self):
        self.shop.add_customer("Іван", "+380501112233")
        with self.assertRaises(ValueError):
            self.shop.add_customer("Анна", "+380501112233")

    def test_update_customer(self):
        self.shop.add_customer("Іван", "+380501112233")
        self.shop.update_customer(1, "Іван П.", "+380501112233")
        self.assertEqual(self.shop.get_customer(1).name, "Іван П.")

    def test_unknown_customer_rejected(self):
        with self.assertRaises(ValueError):
            self.shop.get_customer(99)


class TestOrders(unittest.TestCase):
    def setUp(self):
        self.shop = ShopService()
        self.shop.add_customer("Іван Петренко", "+380501112233")

    def test_create_order_calculates_price(self):
        order = self.shop.create_order(1, "черевики", [1, 4])
        self.assertEqual(order.total_price, 530)
        self.assertEqual(order.status, "Прийнято")

    def test_unknown_customer_rejected(self):
        with self.assertRaises(ValueError):
            self.shop.create_order(99, "черевики", [1])

    def test_empty_services_rejected(self):
        with self.assertRaises(ValueError):
            self.shop.create_order(1, "черевики", [])

    def test_duplicate_services_rejected(self):
        with self.assertRaises(ValueError):
            self.shop.create_order(1, "черевики", [1, 1])

    def test_service_outside_catalog_rejected(self):
        with self.assertRaises(ValueError):
            self.shop.create_order(1, "черевики", [6])

    def test_issue_not_ready_order_rejected(self):
        self.shop.create_order(1, "черевики", [1])
        with self.assertRaises(ValueError):
            self.shop.issue_order(1)

    def test_full_cycle_and_repeat_issue_rejected(self):
        self.shop.create_order(1, "черевики", [1])
        self.shop.advance_order(1)
        self.shop.advance_order(1)
        self.assertEqual(self.shop.issue_order(1).status, "Видано")
        with self.assertRaises(ValueError):
            self.shop.issue_order(1)

    def test_cancel_issued_order_rejected(self):
        self.shop.create_order(1, "черевики", [1])
        self.shop.advance_order(1)
        self.shop.advance_order(1)
        self.shop.issue_order(1)
        with self.assertRaises(ValueError):
            self.shop.cancel_order(1)

    def test_cancel_accepted_order(self):
        self.shop.create_order(1, "черевики", [1])
        self.assertEqual(self.shop.cancel_order(1).status, "Скасовано")

    def test_delete_customer_with_orders_rejected(self):
        self.shop.create_order(1, "черевики", [1])
        with self.assertRaises(ValueError):
            self.shop.delete_customer(1)

    def test_search_is_case_insensitive(self):
        self.shop.create_order(1, "черевики", [1])
        self.assertEqual(len(self.shop.find_orders("ІВАН")), 1)

    def test_short_number_searches_by_order_id(self):
        for i in range(6):
            self.shop.add_customer(f"Клієнт {i}", f"+38050111220{i}")
            self.shop.create_order(i + 1, "туфлі", [2])
        found = self.shop.find_orders("3")
        self.assertEqual([o.id for o in found], [3])

    def test_empty_search_rejected(self):
        with self.assertRaises(ValueError):
            self.shop.find_orders("  ")


if __name__ == "__main__":
    unittest.main()
