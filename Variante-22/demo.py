"""Приклади створення об'єктів предметної області."""
from models import Customer, Order
from services import SERVICES

customer = Customer(1, "Іван Петренко", "+380501112233")
order = Order(1, customer, "черевики", [SERVICES[0], SERVICES[3]])
print(customer)
print(order)
order.change_status("У роботі")
print("Після зміни статусу:", order.status)
try:
    order.change_status("Видано")
except ValueError as err:
    print("Помилка:", err)
