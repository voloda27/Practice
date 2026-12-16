"""Демонстраційні дані та приклади пошуку."""
from services import ShopService

CUSTOMERS = [
    ("Іван Петренко", "+380501112233"),
    ("Анна Коваль", "+380671112233"),
    ("Олег Іванов", "+380931112233"),
    ("Марія Шевченко", "+380991112233"),
    ("Ігор Мельник", "+380661112233"),
]
ORDERS = [  # (клієнт, взуття, послуги, скільки разів просунути статус)
    (1, "черевики", [1, 4], 2),
    (2, "кросівки", [4], 0),
    (3, "чоботи", [3], 1),
    (4, "туфлі", [2, 5], 0),
    (5, "сандалі", [2], 2),
    (1, "кеди", [5], 0),
]


def load_demo_data(shop):
    for name, phone in CUSTOMERS:
        shop.add_customer(name, phone)
    for customer_id, shoe, services, steps in ORDERS:
        order = shop.create_order(customer_id, shoe, services)
        for _ in range(steps):
            shop.advance_order(order.id)


if __name__ == "__main__":
    shop = ShopService()
    load_demo_data(shop)
    print(f"Завантажено клієнтів: {len(shop.customers)}, замовлень: {len(shop.orders)}")
    for query in ["іван", "ІВАН", "марія", "380671", "3", "99", "сидоренко"]:
        print(f"\nЗапит: '{query}'")
        try:
            found = shop.find_orders(query)
            if not found:
                print("   Нічого не знайдено.")
            for order in found:
                print("  ", order)
        except ValueError as err:
            print(f"   Помилка: {err}")
