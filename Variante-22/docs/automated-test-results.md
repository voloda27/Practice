# Результати автоматизованого тестування

Для рівня 4-6 балів автотести необов'язкові; їх додано як розширення. Тести перевіряють реальну поведінку класів і бізнес-логіки (`tests/test_models.py`, `tests/test_services.py`), не використовують `input()` і не змінюють жодних файлів: дані зберігаються лише в пам'яті.

**Повторний запуск після виправлення BUG-001. Дата запуску:** 2026-12-16
**Команда:** `python -m unittest discover -s tests -v`

```
test_create_customer (test_models.TestCustomer.test_create_customer) ... ok
test_due_date_uses_longest_service (test_models.TestOrder.test_due_date_uses_longest_service) ... ok
test_final_status_has_no_next (test_models.TestOrder.test_final_status_has_no_next) ... ok
test_forbidden_transition_raises_and_keeps_status (test_models.TestOrder.test_forbidden_transition_raises_and_keeps_status) ... ok
test_initial_status (test_models.TestOrder.test_initial_status) ... ok
test_total_price_is_sum_of_services (test_models.TestOrder.test_total_price_is_sum_of_services) ... ok
test_valid_transition (test_models.TestOrder.test_valid_transition) ... ok
test_add_customer (test_services.TestCustomers.test_add_customer) ... ok
test_duplicate_phone_rejected (test_services.TestCustomers.test_duplicate_phone_rejected) ... ok
test_empty_name_rejected (test_services.TestCustomers.test_empty_name_rejected) ... ok
test_invalid_phone_rejected (test_services.TestCustomers.test_invalid_phone_rejected) ... ok
test_unknown_customer_rejected (test_services.TestCustomers.test_unknown_customer_rejected) ... ok
test_update_customer (test_services.TestCustomers.test_update_customer) ... ok
test_cancel_accepted_order (test_services.TestOrders.test_cancel_accepted_order) ... ok
test_cancel_issued_order_rejected (test_services.TestOrders.test_cancel_issued_order_rejected) ... ok
test_create_order_calculates_price (test_services.TestOrders.test_create_order_calculates_price) ... ok
test_delete_customer_with_orders_rejected (test_services.TestOrders.test_delete_customer_with_orders_rejected) ... ok
test_duplicate_services_rejected (test_services.TestOrders.test_duplicate_services_rejected) ... ok
test_empty_search_rejected (test_services.TestOrders.test_empty_search_rejected) ... ok
test_empty_services_rejected (test_services.TestOrders.test_empty_services_rejected) ... ok
test_full_cycle_and_repeat_issue_rejected (test_services.TestOrders.test_full_cycle_and_repeat_issue_rejected) ... ok
test_issue_not_ready_order_rejected (test_services.TestOrders.test_issue_not_ready_order_rejected) ... ok
test_search_is_case_insensitive (test_services.TestOrders.test_search_is_case_insensitive) ... ok
test_service_outside_catalog_rejected (test_services.TestOrders.test_service_outside_catalog_rejected) ... ok
test_short_number_searches_by_order_id (test_services.TestOrders.test_short_number_searches_by_order_id) ... ok
test_unknown_customer_rejected (test_services.TestOrders.test_unknown_customer_rejected) ... ok

----------------------------------------------------------------------
Ran 26 tests in 0.001s

OK
```

**Підсумок:** виконано 26 тестів, усі успішні (OK). Ручні результати - у `manual-test-results.md`.
