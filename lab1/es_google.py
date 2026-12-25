"""Експертна система продукційного типу з прямим виведенням
(пошук завширшки). Тема: вибір способу пошуку в Google."""
from collections import deque

QUESTIONS = {
    "потрібен_документ": "Чи потрібен вам документ (файл)?",
    "для_навчання": "Матеріал потрібен для навчання?",
    "відомий_сайт": "Чи знаєте ви сайт, де шукати?",
    "точна_цитата": "Чи пам'ятаєте ви точну фразу?",
    "зайві_результати": "Чи заважають зайві результати?",
}

# (номер, умови (не більше двох), висновок)
RULES = [
    ("R1", {"потрібен_документ": True}, ("фільтр_типу", True)),
    ("R2", {"фільтр_типу": True, "для_навчання": True}, ("формат_pdf", True)),
    ("R3", {"формат_pdf": True, "відомий_сайт": True}, ("запит_сайт_і_pdf", True)),
    ("R4", {"формат_pdf": True, "відомий_сайт": False}, ("запит_pdf", True)),
    ("R5", {"потрібен_документ": False, "відомий_сайт": True}, ("запит_сайт", True)),
    ("R6", {"потрібен_документ": False, "точна_цитата": True}, ("запит_лапки", True)),
    ("R7", {"відомий_сайт": False, "зайві_результати": True}, ("запит_мінус", True)),
    ("R8", {"фільтр_типу": True, "для_навчання": False}, ("запит_тип_файлу", True)),
]

ADVICE = {
    "запит_сайт_і_pdf": "site:kpi.kharkov.ua експертні системи filetype:pdf",
    "запит_pdf": "експертні системи filetype:pdf",
    "запит_сайт": "site:kpi.kharkov.ua розклад занять",
    "запит_лапки": '"пряме логічне виведення"',
    "запит_мінус": "додайте -слово, наприклад: ягуар -автомобіль",
    "запит_тип_файлу": "бланк заяви filetype:docx",
}


def ask(variable):
    while True:
        answer = input(QUESTIONS[variable] + " (так/ні): ").strip().lower()
        if answer in ("так", "ні"):
            return answer == "так"
        print("Введіть «так» або «ні».")


def infer(initial, get_value=ask):
    """Повертає робочу пам'ять, ланцюг правил і протокол перевірок."""
    memory = dict(initial)          # немає ключа = NI, є ключ = I
    queue = deque(memory)           # черга змінних виведення (FIFO)
    fired, chain, protocol = set(), [], []
    while queue:
        current = queue[0]
        for name, conditions, (variable, value) in RULES:
            if name in fired or current not in conditions:
                continue
            true = True
            ordered = sorted(conditions, key=lambda v: v != current)
            for number, item in enumerate(ordered, 1):
                if item not in memory:
                    if item not in QUESTIONS:   # проміжна змінна ще не виведена
                        true = False
                        break
                    memory[item] = get_value(item)
                    queue.append(item)
                result = memory[item] == conditions[item]
                protocol.append((name, number, item, result))
                if not result:
                    true = False
                    break
            if true:
                fired.add(name)
                memory[variable] = value
                queue.append(variable)
                chain.append((name, conditions, variable))
        queue.popleft()
    return memory, chain, protocol


def text(value):
    return "так" if value else "ні"


def main():
    print("Порадник із пошуку в Google. Почнімо з одного факту.")
    start = "потрібен_документ"
    memory, chain, _ = infer({start: ask(start)})
    results = [ADVICE[v] for _, _, v in chain if v in ADVICE]
    if results:
        print("\nРезультат експертизи:")
        for item in results:
            print(" -", item)
    else:
        print("\nПравил не знайдено: шукайте за ключовими словами.")
    if chain and input("\nПоказати ланцюг висновків? (так/ні): ").strip().lower() == "так":
        for name, conditions, variable in chain:
            left = " І ".join(f"{k}={text(v)}" for k, v in conditions.items())
            print(f"{name}: ЯКЩО {left}, ТО {variable}=так")


if __name__ == "__main__":
    main()

