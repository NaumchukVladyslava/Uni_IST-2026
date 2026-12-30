def ask_yes_no(question):
    while True:
        answer = input(f"{question} (так/ні): ").strip().lower()
        if answer in ("так", "т", "yes", "y"):
            return True
        if answer in ("ні", "н", "no", "n"):
            return False
        print("Введіть «так» або «ні».")


def ask_number(question, minimum=0.0):
    while True:
        try:
            value = float(input(question).strip().replace(",", "."))
            if value >= minimum:
                return value
            print(f"Число має бути не меншим за {minimum}.")
        except ValueError:
            print("Введіть коректне число.")


def main():
    print("=" * 68)
    print("ПРОДУКЦІЙНА МОДЕЛЬ — ЗДІЙСНЕННЯ ПОКУПКИ В ТОРГОВОМУ ЦЕНТРІ")
    print("=" * 68)

    print("\nВведіть початкові факти:")
    product_selected = ask_yes_no("Покупець обрав товар?")
    product_available = ask_yes_no("Товар є в наявності?")
    quantity_available = ask_yes_no("Потрібна кількість товару є в наявності?")
    payment_method_selected = ask_yes_no("Покупець обрав спосіб оплати?")
    payment_confirmed = ask_yes_no("Оплату підтверджено?")

    quantity = ask_number("Кількість товару: ", 1)
    price = ask_number("Ціна однієї одиниці товару (грн): ", 0.01)
    total = round(quantity * price, 2)

    facts = {
        "customer_in_mall": True,
        "product_selected": product_selected,
        "product_available": product_available,
        "quantity_available": quantity_available,
        "payment_method_selected": payment_method_selected,
        "payment_confirmed": payment_confirmed,
        "total_cost": total,
    }

    rules = [
        ("П1", 6, "покупець перебуває у торговому центрі",
         lambda f: f.get("customer_in_mall") is True,
         "shopping_started", True, "Розпочати процес покупки."),
        ("П2", 5, "товар обрано і він є в наявності",
         lambda f: f.get("product_selected") and f.get("product_available"),
         "product_can_be_purchased", True, "Дозволити оформлення покупки."),
        ("П3", 5, "потрібна кількість товару є в наявності",
         lambda f: f.get("quantity_available"),
         "quantity_approved", True, "Підтвердити кількість товару."),
        ("П4", 4, "спосіб оплати обрано",
         lambda f: f.get("payment_method_selected"),
         "payment_ready", True, "Підготувати оплату."),
        ("П5", 3, "покупку розпочато, товар доступний і кількість підтверджена",
         lambda f: f.get("shopping_started") and f.get("product_can_be_purchased")
                   and f.get("quantity_approved"),
         "purchase_accepted", True, "Підтвердити замовлення покупця."),
        ("П6", 2, "покупку підтверджено, оплату підготовлено та підтверджено",
         lambda f: f.get("purchase_accepted") and f.get("payment_ready")
                   and f.get("payment_confirmed"),
         "payment_completed", True, "Завершити оплату покупки."),
        ("П7", 1, "оплату завершено",
         lambda f: f.get("payment_completed"),
         "receipt_issued", True, "Сформувати та видати чек."),
    ]

    print("\n--- Початкова база фактів ---")
    for key, value in facts.items():
        print(f"{key}: {value}")

    print("\n--- Механізм прямого логічного висновку ---")
    fired = set()
    changed = True
    while changed:
        changed = False
        for rule_id, priority, condition_text, condition, new_key, new_value, action in rules:
            if rule_id not in fired and condition(facts):
                facts[new_key] = new_value
                fired.add(rule_id)
                changed = True
                print(f"{rule_id} (пріоритет {priority}):")
                print(f"  ЯКЩО {condition_text}, ТО {action}")
                print(f"  Новий факт: {new_key} = {new_value}")

    print("\n--- Результат покупки ---")
    if facts.get("receipt_issued"):
        print("ПОКУПКУ УСПІШНО ЗАВЕРШЕНО.")
        print(f"Кількість товару: {quantity:g}")
        print(f"Сума до сплати: {total:.2f} грн")
        print("Оплату завершено, чек сформовано.")
    else:
        print("ПОКУПКУ НЕ ЗАВЕРШЕНО.")
        problems = []
        if not product_selected:
            problems.append("покупець не обрав товар")
        if not product_available:
            problems.append("товар відсутній у продажу")
        if not quantity_available:
            problems.append("потрібної кількості товару немає в наявності")
        if not payment_method_selected:
            problems.append("не обрано спосіб оплати")
        if not payment_confirmed:
            problems.append("оплату не підтверджено")
        for problem in problems:
            print("- " + problem)

    print("\nАктивовані правила:", ", ".join(sorted(fired)) if fired else "немає")


if __name__ == "__main__":
    main()
