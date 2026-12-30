from collections import defaultdict, deque


class SemanticNetwork:
    def __init__(self):
        self.edges = defaultdict(list)

    def add(self, source, relation, target):
        self.edges[source].append((relation, target))

    def show(self):
        print("\nСЕМАНТИЧНА МЕРЕЖА ТОРГОВОГО ЦЕНТРУ")
        print("-" * 82)
        for source, links in self.edges.items():
            for relation, target in links:
                print(f"{source:29} --[{relation}]--> {target}")

    def describe(self, node):
        print(f"\nЗв'язки поняття «{node}»:")
        links = self.edges.get(node, [])
        if not links:
            print("Вихідних зв'язків не знайдено.")
            return
        for relation, target in links:
            print(f"- {relation}: {target}")

    def find_path(self, start, goal):
        queue = deque([(start, [start])])
        visited = {start}
        while queue:
            current, path = queue.popleft()
            if current == goal:
                return path
            for _, target in self.edges.get(current, []):
                if target not in visited:
                    visited.add(target)
                    queue.append((target, path + [target]))
        return None


def build_network():
    net = SemanticNetwork()

    # Загальні поняття та їхні зв'язки
    net.add("Покупець", "здійснює", "Покупка")
    net.add("Покупка", "відбувається у", "Торговий центр")
    net.add("Торговий центр", "містить", "Магазин")
    net.add("Магазин", "пропонує", "Товар")
    net.add("Покупець", "обирає", "Товар")
    net.add("Покупка", "містить", "Замовлення")
    net.add("Замовлення", "має", "Кількість товару")
    net.add("Замовлення", "має", "Загальна вартість")
    net.add("Покупець", "обирає", "Спосіб оплати")
    net.add("Спосіб оплати", "використовується для", "Оплата")
    net.add("Оплата", "підтверджує", "Покупка")
    net.add("Оплата", "формує", "Чек")

    return net


def main():
    net = build_network()
    net.show()

    while True:
        print("\nМЕНЮ")
        print("1 — переглянути зв'язки поняття")
        print("2 — знайти шлях між поняттями")
        print("3 — показати шлях від покупця до чека")
        print("0 — вихід")
        choice = input("Ваш вибір: ").strip()

        if choice == "1":
            node = input("Введіть назву поняття: ").strip()
            net.describe(node)
        elif choice == "2":
            start = input("Початкове поняття: ").strip()
            goal = input("Кінцеве поняття: ").strip()
            path = net.find_path(start, goal)
            if path:
                print("Знайдений шлях:")
                print(" -> ".join(path))
            else:
                print("Шлях не знайдено. Перевірте назви понять і напрямок зв'язків.")
        elif choice == "3":
            path = net.find_path("Покупець", "Чек")

            if path:
                print("\nШлях від покупця до чека:")
                print(" -> ".join(path))
            else:
                print("Шлях не знайдено.")

        elif choice == "0":
            print("Роботу завершено.")
            break
        else:
            print("Невірний пункт меню.")


if __name__ == "__main__":
    main()
