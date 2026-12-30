class Frame:
    def __init__(self, name, parent=None, slots=None):
        self.name = name
        self.parent = parent
        self.slots = slots or {}

    def get_slot(self, slot_name):
        data = self.slots.get(slot_name)
        if data is not None and data.get("value") is not None:
            return data["value"]
        if self.parent:
            return self.parent.get_slot(slot_name)
        return None

    def set_slot(self, slot_name, value, method="Із зовнішніх джерел"):
        old_value = self.get_slot(slot_name)
        self.slots[slot_name] = {"value": value, "method": method}

        # Автоматична процедура IF-ADDED спрацьовує після зміни слота
        if value != old_value:
            print(f"[IF-ADDED] Фрейм «{self.name}»: "
                  f"слот «{slot_name}» = {value}")

    def all_slots(self):
        result = self.parent.all_slots() if self.parent else {}
        result.update(self.slots)
        return result

    def show(self):
        print(f"\nФрейм: {self.name}")
        print(f"АКО (батьківський фрейм): "
              f"{self.parent.name if self.parent else 'немає'}")

        for name, data in self.all_slots().items():
            print(f"  {name:23} = {str(data.get('value')):27} | "
                  f"{data.get('method', 'Через наслідування')}")


def make_slot(value=None, method="За замовчуванням"):
    return {"value": value, "method": method}


def main():
    print("=" * 70)
    print("ФРЕЙМОВА МОДЕЛЬ — ЗДІЙСНЕННЯ ПОКУПКИ В ТОРГОВОМУ ЦЕНТРІ")
    print("=" * 70)

    # Фрейми-прототипи
    person = Frame("ЛЮДИНА", slots={
        "Ім'я": make_slot(None, "Із зовнішніх джерел"),
        "Контакт": make_slot(None, "Із зовнішніх джерел"),
    })

    product = Frame("ТОВАР", slots={
        "Назва": make_slot(None, "Із зовнішніх джерел"),
        "Категорія": make_slot(None, "Із зовнішніх джерел"),
        "Ціна, грн": make_slot(None, "Із зовнішніх джерел"),
        "Наявність": make_slot(True, "За замовчуванням"),
    })

    shop = Frame("МАГАЗИН", slots={
        "Назва": make_slot(None, "Із зовнішніх джерел"),
        "Поверх": make_slot(None, "Із зовнішніх джерел"),
        "Графік роботи": make_slot(None, "Із зовнішніх джерел"),
    })

    mall = Frame("ТОРГОВИЙ ЦЕНТР", slots={
        "Назва": make_slot(None, "Із зовнішніх джерел"),
        "Кількість магазинів": make_slot(None, "Із зовнішніх джерел"),
        "Інфраструктура": make_slot(None, "Із зовнішніх джерел"),
    })

    # Фрейми-ролі успадковують слоти прототипів
    customer = Frame("ПОКУПЕЦЬ", parent=person, slots={
        "Статус": make_slot("Звичайний покупець"),
        "Спосіб оплати": make_slot(None),
    })

    # Введення даних покупки
    customer_name = input("Ім'я покупця: ").strip()
    product_name = input("Назва товару: ").strip()
    category = input("Категорія товару: ").strip()
    payment = input("Спосіб оплати: ").strip()

    try:
        quantity = int(input("Кількість товару: ").strip())
        if quantity < 1:
            raise ValueError
    except ValueError:
        print("Некоректна кількість. Використано значення 1.")
        quantity = 1

    try:
        price = float(
            input("Ціна за одиницю, грн: ").strip().replace(",", ".")
        )
        if price <= 0:
            raise ValueError
    except ValueError:
        print("Некоректна ціна. Використано значення 1 грн.")
        price = 1.0

    customer_instance = Frame(
        "ПОКУПЕЦЬ",
        parent=customer,
        slots={
            "Ім'я": make_slot(customer_name, "Із зовнішніх джерел"),
            "Спосіб оплати": make_slot(payment, "Із зовнішніх джерел"),
        }
    )

    product_instance = Frame(
        "ТОВАР",
        parent=product,
        slots={
            "Назва": make_slot(product_name, "Із зовнішніх джерел"),
            "Категорія": make_slot(category, "Із зовнішніх джерел"),
            "Ціна, грн": make_slot(price, "Із зовнішніх джерел"),
        }
    )

    shop_instance = Frame("МАГАЗИН", parent=shop)
    mall_instance = Frame("ТОРГОВИЙ ЦЕНТР", parent=mall)

    purchase = Frame("ПОКУПКА", slots={
        "Покупець": make_slot(customer_instance.name, "Із зовнішніх джерел"),
        "Торговий центр": make_slot(mall_instance.name, "Із зовнішніх джерел"),
        "Магазин": make_slot(shop_instance.name, "Із зовнішніх джерел"),
        "Товар": make_slot(product_instance.name, "Із зовнішніх джерел"),
        "Кількість": make_slot(quantity, "Із зовнішніх джерел"),
        "Ціна за одиницю, грн": make_slot(price, "Із зовнішніх джерел"),
        "Загальна сума, грн": make_slot(
            round(quantity * price, 2),
            "За формулою: кількість × ціна"
        ),
        "Спосіб оплати": make_slot(payment, "Із зовнішніх джерел"),
        "Статус": make_slot("Створено", "За замовчуванням"),
    })

    # Автоматична процедура IF-NEEDED запитує відсутнє значення
    def get_required(frame, slot_name):
        value = frame.get_slot(slot_name)

        if value is None:
            value = input(
                f"[IF-NEEDED] Введіть значення слота «{slot_name}»: "
            )
            frame.set_slot(
                slot_name, value, "Через приєднану процедуру"
            )

        return value

    print("\n--- Фрейми-прототипи та екземпляри ---")
    person.show()
    customer.show()
    customer_instance.show()
    product.show()
    product_instance.show()
    shop_instance.show()
    mall_instance.show()

    print("\n--- Фрейм-ситуація покупки ---")
    purchase.show()

    print("\n--- Сценарій здійснення покупки ---")
    scenes = [
        "1. Покупець відвідує торговий центр.",
        "2. Покупець заходить до магазину.",
        "3. Обирає товар та потрібну кількість.",
        "4. Перевіряється наявність товару.",
        "5. Розраховується загальна вартість покупки.",
        "6. Покупець обирає спосіб оплати та оплачує товар.",
        "7. Формується чек, покупка завершується.",
    ]

    for scene in scenes:
        print(scene)

    print("\n--- Перевірка слотів і наслідування ---")
    print("Ім'я покупця:", get_required(customer_instance, "Ім'я"))
    print("Статус покупця (успадковано):",
          customer_instance.get_slot("Статус"))
    print("Графік роботи магазину (успадковано):",
          shop_instance.get_slot("Графік роботи"))
    print("Кількість магазинів у ТЦ (успадковано):",
          mall_instance.get_slot("Кількість магазинів"))
    print("Загальна сума покупки:",
          purchase.get_slot("Загальна сума, грн"), "грн")

    purchase.set_slot(
        "Статус", "Оплачено", "Через приєднану процедуру"
    )

    print("Підсумок: фрейм покупки оновлено, сценарій завершено.")


if __name__ == "__main__":
    main()