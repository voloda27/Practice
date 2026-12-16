# Структура даних

Дані зберігаються в оперативній пам'яті у списках Python всередині `ShopService`: `customers: list[Customer]`, `orders: list[Order]`. Ідентифікатори присвоюються лічильниками (`_next_customer_id`, `_next_order_id`). Каталог послуг - список кортежів `(назва, ціна, днів)` у `services.py`.

| Клас | Атрибути | Методи |
|---|---|---|
| Customer | id: int, name: str, phone: str | `__str__` |
| Order | id: int, customer: Customer, shoe_type: str, services: list, created_at: date, due_date: date, total_price: float, status: str | `can_change_to`, `change_status`, `__str__` |
| ShopService | customers, orders | `add_customer`, `update_customer`, `delete_customer`, `create_order`, `advance_order`, `issue_order`, `cancel_order`, `find_orders` |

**Зв'язки:** Customer 1 — 0..* Order (замовлення посилається на клієнта); ShopService агрегує списки клієнтів і замовлень.
