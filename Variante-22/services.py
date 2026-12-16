"""Бізнес-логіка: облік клієнтів і замовлень (дані зберігаються в пам'яті)."""
from models import (Customer, Order, ACCEPTED, IN_PROGRESS, READY, ISSUED,
                    CANCELLED)

# каталог послуг: (назва, ціна грн, тривалість днів)
SERVICES = [
    ("Заміна підошви", 450, 5),
    ("Заміна набійок", 120, 1),
    ("Заміна блискавки", 200, 2),
    ("Чистка та полірування", 80, 1),
    ("Розтягування взуття", 150, 2),
]

MAX_TEXT_LENGTH = 60


class ShopService:
    def __init__(self):
        self.customers = []
        self.orders = []
        self._next_customer_id = 1
        self._next_order_id = 1

    @staticmethod
    def _find_by_id(items, item_id, not_found_message):
        """Спільний пошук об'єкта за ID (використовують клієнти й замовлення)."""
        for item in items:
            if item.id == item_id:
                return item
        raise ValueError(not_found_message.format(item_id))

    # ---------- клієнти ----------
    def _validate_customer(self, name, phone, ignore_id=None):
        name = name.strip()
        phone = phone.strip().replace(" ", "")
        if not name:
            raise ValueError("Ім'я не може бути порожнім.")
        if len(name) > MAX_TEXT_LENGTH:
            raise ValueError(f"Ім'я не може бути довшим за {MAX_TEXT_LENGTH} символів.")
        digits = phone.lstrip("+")
        if not digits.isdigit() or not 10 <= len(digits) <= 13:
            raise ValueError("Телефон має містити 10-13 цифр (можливий '+' на початку).")
        if any(c.phone == phone and c.id != ignore_id for c in self.customers):
            raise ValueError("Клієнт із таким телефоном уже існує.")
        return name, phone

    def add_customer(self, name, phone):
        name, phone = self._validate_customer(name, phone)
        customer = Customer(self._next_customer_id, name, phone)
        self._next_customer_id += 1
        self.customers.append(customer)
        return customer

    def get_customer(self, customer_id):
        return self._find_by_id(self.customers, customer_id, "Клієнта з ID {} не знайдено.")

    def update_customer(self, customer_id, name, phone):
        customer = self.get_customer(customer_id)
        customer.name, customer.phone = self._validate_customer(name, phone, customer_id)
        return customer

    def delete_customer(self, customer_id):
        customer = self.get_customer(customer_id)
        if any(o.customer.id == customer_id for o in self.orders):
            raise ValueError("Не можна видалити клієнта, який має замовлення.")
        self.customers.remove(customer)
        return customer

    # ---------- замовлення ----------
    def create_order(self, customer_id, shoe_type, service_numbers):
        """Основний бізнес-сценарій: приймання замовлення з розрахунком вартості."""
        customer = self.get_customer(customer_id)
        shoe_type = shoe_type.strip()
        if not shoe_type:
            raise ValueError("Вкажіть тип взуття.")
        if len(shoe_type) > MAX_TEXT_LENGTH:
            raise ValueError(f"Тип взуття не може бути довшим за {MAX_TEXT_LENGTH} символів.")
        if not service_numbers:
            raise ValueError("Оберіть хоча б одну послугу.")
        if len(set(service_numbers)) != len(service_numbers):
            raise ValueError("Послуги не повинні повторюватися.")
        chosen = []
        for n in service_numbers:
            if not 1 <= n <= len(SERVICES):
                raise ValueError(f"Послуги з номером {n} немає в каталозі.")
            chosen.append(SERVICES[n - 1])
        order = Order(self._next_order_id, customer, shoe_type, chosen)
        self._next_order_id += 1
        self.orders.append(order)
        return order

    def get_order(self, order_id):
        return self._find_by_id(self.orders, order_id, "Замовлення з ID {} не знайдено.")

    def advance_order(self, order_id):
        """Перевести замовлення на наступний етап: Прийнято -> У роботі -> Готово."""
        order = self.get_order(order_id)
        if order.status == ACCEPTED:
            order.change_status(IN_PROGRESS)
        elif order.status == IN_PROGRESS:
            order.change_status(READY)
        else:
            raise ValueError(f"Замовлення зі статусом '{order.status}' не можна просувати далі.")
        return order

    def issue_order(self, order_id):
        """Завершення процесу: видача готового замовлення клієнту."""
        order = self.get_order(order_id)
        if order.status == ISSUED:
            raise ValueError("Замовлення вже видано.")
        if order.status != READY:
            raise ValueError(f"Видати можна лише готове замовлення (зараз: '{order.status}').")
        order.change_status(ISSUED)
        return order

    def cancel_order(self, order_id):
        order = self.get_order(order_id)
        if not order.can_change_to(CANCELLED):
            raise ValueError(f"Замовлення зі статусом '{order.status}' скасувати не можна.")
        order.change_status(CANCELLED)
        return order

    def find_orders(self, query):
        query = query.strip().lower()
        if not query:
            raise ValueError("Введіть текст для пошуку.")
        by_id = query.isdigit() and len(query) < 5  # короткі числа - це ID замовлення
        return [o for o in self.orders
                if (by_id and query == str(o.id))
                or (not by_id and (query in o.customer.name.lower()
                                   or query in o.customer.phone))]
