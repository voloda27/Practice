# Патерн проєктування (День 14)

## Аналіз проєкту
Зараз вартість замовлення завжди дорівнює сумі цін послуг (`Order.__init__`). Реальний сервіс має кілька правил ціноутворення: термінове виконання з націнкою, знижка постійному клієнту. Якщо додавати їх умовами `if/else` в `Order` або `ShopService`, код швидко розростеться й кожне нове правило доведеться вносити в уже протестований метод.

## Обраний патерн: Strategy (Стратегія)
**Призначення.** Виносить сімейство взаємозамінних алгоритмів в окремі класи з однаковим інтерфейсом, щоб алгоритм можна було обирати під час роботи програми, не змінюючи код, що його використовує.

## Учасники в проєкті
| Роль у патерні | Клас у проєкті |
|---|---|
| Strategy (інтерфейс) | `PricingStrategy` з методом `calculate(base_price, base_days)` |
| ConcreteStrategy | `StandardPricing` (сума цін), `UrgentPricing` (+30%, термін вдвічі коротший), `LoyaltyPricing` (-10%) |
| Context | `ShopService.create_order`, який обирає стратегію й викликає `calculate` |

## Можливе застосування (ескіз)
```python
class PricingStrategy:
    def calculate(self, base_price, base_days):
        raise NotImplementedError


class StandardPricing(PricingStrategy):
    def calculate(self, base_price, base_days):
        return base_price, base_days


class UrgentPricing(PricingStrategy):
    def calculate(self, base_price, base_days):
        return round(base_price * 1.3, 2), max(1, base_days // 2)

# у ShopService.create_order:
# price, days = strategy.calculate(sum_of_prices, max_days)
```

## Користь для проєкту
- Нове правило ціноутворення - це новий клас, а не зміна існуючого методу.
- Кожну стратегію можна тестувати окремо.
- Прибираються розгалуження за типом замовлення.

## Статус реалізації
Для III рівня (4-6 балів) реалізація патерна не вимагається, тому в коді поки збережено розрахунок за сумою цін. Патерн описано й обґрунтовано для подальшого розвитку (рівні 7-9 і вище).

Інші розглянуті патерни: **State** (для статусів замовлення; наразі правила переходів достатньо описує словник `NEXT_STATUS`) і **Factory Method** (створення послуг; каталог невеликий і незмінний).
