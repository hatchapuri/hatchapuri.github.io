TITLE = "Задача 24. TLB"
TOPIC = "Память"
CONDITION = """Время доступа к оперативной памяти — 100 нс. Время поиска в TLB — 10 нс.
Вероятность попадания в TLB — 90%.
Требуется определить среднее время доступа к памяти, учитывая, что при
промахе TLB выполняются дополнительное обращение к таблице страниц и
обращение к данным."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
MEMORY_NS = 100
TLB_NS = 10
HIT_RATE = 0.90
# ==========================================


def fmt(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def main():
    print(TITLE, "\n")
    hit = TLB_NS + MEMORY_NS
    miss = TLB_NS + MEMORY_NS + MEMORY_NS
    print("TLB — быстрый кэш процессора для записей таблицы страниц.\n")
    print(f"Попадание в TLB:  поиск в TLB + обращение к данным = {TLB_NS} + {MEMORY_NS} = {hit} нс")
    print(f"Промах TLB:       поиск в TLB + таблица страниц + данные = "
          f"{TLB_NS} + {MEMORY_NS} + {MEMORY_NS} = {miss} нс")

    eat = HIT_RATE * hit + (1 - HIT_RATE) * miss
    print("\nСреднее (эффективное) время доступа:")
    print(f"  EAT = h x T_попадания + (1 - h) x T_промаха")
    print(f"      = {fmt(HIT_RATE)} x {hit} + {fmt(1 - HIT_RATE)} x {miss}")
    print(f"      = {fmt(HIT_RATE * hit)} + {fmt((1 - HIT_RATE) * miss)} = {fmt(eat)} нс")

    print(f"\nОтвет: {fmt(eat)} нс.")
    print(f"Без TLB каждое обращение стоило бы {2 * MEMORY_NS} нс (таблица + данные),")
    print(f"так что TLB ускоряет доступ в {2 * MEMORY_NS / eat:.2f} раза.")


if __name__ == "__main__":
    main()
