"""Класи предметної області."""
from datetime import date, timedelta

ACCEPTED = "Прийнято"
IN_PROGRESS = "У роботі"
READY = "Готово"
ISSUED = "Видано"
CANCELLED = "Скасовано"

# дозволені переходи між статусами
NEXT_STATUS = {
    ACCEPTED: [IN_PROGRESS, CANCELLED],
    IN_PROGRESS: [READY, CANCELLED],
    READY: [ISSUED],
    ISSUED: [],
    CANCELLED: [],
}


class Customer:
    def __init__(self, customer_id, name, phone):
        self.id = customer_id
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"[{self.id}] {self.name}, тел. {self.phone}"


class Order:
    def __init__(self, order_id, customer, shoe_type, services):
        """services - список кортежів (назва, ціна, днів)."""
        self.id = order_id
        self.customer = customer
        self.shoe_type = shoe_type
        self.services = services
        self.created_at = date.today()
        self.total_price = sum(s[1] for s in services)
        self.due_date = self.created_at + timedelta(days=max(s[2] for s in services))
        self.status = ACCEPTED

    def allowed_next(self):
        """Статуси, у які замовлення можна перевести з поточного."""
        return NEXT_STATUS[self.status]

    def can_change_to(self, new_status):
        return new_status in self.allowed_next()

    def change_status(self, new_status):
        if not self.can_change_to(new_status):
            allowed = ", ".join(self.allowed_next()) or "немає"
            raise ValueError(f"Перехід '{self.status}' -> '{new_status}' заборонено. "
                             f"Дозволені переходи: {allowed}.")
        self.status = new_status

    def __str__(self):
        names = ", ".join(s[0] for s in self.services)
        return (f"Замовлення #{self.id} | {self.customer.name} | {self.shoe_type} | "
                f"{names} | {self.total_price:.2f} грн | "
                f"готово до {self.due_date} | {self.status}")
