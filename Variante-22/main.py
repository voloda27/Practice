"""Консольне меню застосунку."""
from services import ShopService, SERVICES

PROGRAM_NAME = "Система управління сервісом ремонту взуття"
VARIANT_NUMBER = 22


def ask_int(prompt):
    try:
        value = int(input(prompt).strip())
    except ValueError:
        raise ValueError("Потрібно ввести ціле число.")
    if value <= 0:
        raise ValueError("ID має бути додатним числом.")
    return value


def show(items, empty_message):
    if not items:
        print(empty_message)
    for item in items:
        print("  ", item)


def confirm(prompt):
    return input(prompt + " (так/ні): ").strip().lower() in ("так", "т", "y", "yes")


class App:
    def __init__(self):
        self.shop = ShopService()

    def add_customer(self):
        c = self.shop.add_customer(input("Ім'я клієнта: "), input("Телефон: "))
        print(f"Клієнта додано: {c}")

    def list_customers(self):
        show(self.shop.customers, "Список клієнтів порожній.")

    def edit_customer(self):
        customer = self.shop.get_customer(ask_int("ID клієнта: "))
        print(f"Поточні дані: {customer}")
        name = input("Нове ім'я (Enter - залишити): ") or customer.name
        phone = input("Новий телефон (Enter - залишити): ") or customer.phone
        print(f"Оновлено: {self.shop.update_customer(customer.id, name, phone)}")

    def delete_customer(self):
        customer = self.shop.get_customer(ask_int("ID клієнта: "))
        if confirm(f"Видалити клієнта {customer}?"):
            self.shop.delete_customer(customer.id)
            print("Клієнта видалено.")
        else:
            print("Видалення скасовано.")

    def list_services(self):
        for i, (name, price, days) in enumerate(SERVICES, 1):
            print(f"   {i}. {name} - {price} грн, {days} дн.")

    def create_order(self):
        customer = self.shop.get_customer(ask_int("ID клієнта: "))
        print(f"Клієнт: {customer}")
        shoe = input("Тип взуття: ")
        self.list_services()
        raw = input("Номери послуг через кому (напр. 1,4): ")
        try:
            numbers = [int(x) for x in raw.split(",") if x.strip()]
        except ValueError:
            raise ValueError("Номери послуг мають бути числами.")
        order = self.shop.create_order(customer.id, shoe, numbers)
        print("Замовлення прийнято!")
        print(f"   {order}")

    def list_orders(self):
        show(self.shop.orders, "Замовлень ще немає.")

    def advance_order(self):
        order = self.shop.advance_order(ask_int("ID замовлення: "))
        print(f"Статус змінено: {order}")

    def issue_order(self):
        order = self.shop.issue_order(ask_int("ID замовлення: "))
        print(f"Замовлення видано клієнту {order.customer.name}: {order}")

    def cancel_order(self):
        order_id = ask_int("ID замовлення: ")
        if confirm(f"Скасувати замовлення #{order_id}?"):
            print(f"Скасовано: {self.shop.cancel_order(order_id)}")
        else:
            print("Скасування відмінено.")

    def find_orders(self):
        found = self.shop.find_orders(input("Пошук (ім'я, телефон від 5 цифр або ID замовлення): "))
        show(found, "Нічого не знайдено.")

    def run(self):
        items = [
            ("Додати клієнта", self.add_customer),
            ("Переглянути клієнтів", self.list_customers),
            ("Редагувати клієнта", self.edit_customer),
            ("Видалити клієнта", self.delete_customer),
            ("Каталог послуг", self.list_services),
            ("Створити замовлення", self.create_order),
            ("Переглянути замовлення", self.list_orders),
            ("Перевести замовлення на наступний етап", self.advance_order),
            ("Видати готове замовлення", self.issue_order),
            ("Скасувати замовлення", self.cancel_order),
            ("Знайти замовлення", self.find_orders),
        ]
        while True:
            print("\n" + "-" * 45)
            print("ГОЛОВНЕ МЕНЮ")
            for i, (label, _) in enumerate(items, 1):
                print(f"  {i}. {label}")
            print("  0. Вихід")
            try:
                choice = input("Ваш вибір: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nВведення завершено. Вихід із програми.")
                break
            if choice == "0":
                print("Роботу завершено. До побачення!")
                break
            if not choice.isdigit() or not 1 <= int(choice) <= len(items):
                print("Невірний пункт меню. Спробуйте ще раз.")
                continue
            try:
                items[int(choice) - 1][1]()
            except ValueError as err:
                print(f"Помилка: {err}")
            except (EOFError, KeyboardInterrupt):
                print("\nОперацію перервано.")


def main():
    print("=" * 55)
    print(f"  {PROGRAM_NAME}")
    print(f"  Варіант № {VARIANT_NUMBER}")
    print("=" * 55)
    print("Програму успішно запущено.")
    App().run()


if __name__ == "__main__":
    main()
