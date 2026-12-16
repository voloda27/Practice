import unittest
from datetime import date, timedelta

from models import Customer, Order, ACCEPTED, IN_PROGRESS, ISSUED

SERVICES = [("Заміна підошви", 450, 5), ("Чистка та полірування", 80, 1)]


class TestCustomer(unittest.TestCase):
    def test_create_customer(self):
        customer = Customer(1, "Іван Петренко", "+380501112233")
        self.assertEqual(customer.id, 1)
        self.assertEqual(customer.phone, "+380501112233")
        self.assertIn("Іван Петренко", str(customer))


class TestOrder(unittest.TestCase):
    def setUp(self):
        customer = Customer(1, "Іван Петренко", "+380501112233")
        self.order = Order(1, customer, "черевики", SERVICES)

    def test_initial_status(self):
        self.assertEqual(self.order.status, ACCEPTED)

    def test_total_price_is_sum_of_services(self):
        self.assertEqual(self.order.total_price, 530)

    def test_due_date_uses_longest_service(self):
        self.assertEqual(self.order.due_date, date.today() + timedelta(days=5))

    def test_valid_transition(self):
        self.order.change_status(IN_PROGRESS)
        self.assertEqual(self.order.status, IN_PROGRESS)

    def test_forbidden_transition_raises_and_keeps_status(self):
        with self.assertRaises(ValueError):
            self.order.change_status(ISSUED)
        self.assertEqual(self.order.status, ACCEPTED)

    def test_final_status_has_no_next(self):
        self.order.status = ISSUED
        self.assertEqual(self.order.allowed_next(), [])


if __name__ == "__main__":
    unittest.main()
