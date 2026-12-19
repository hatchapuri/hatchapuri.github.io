TITLE = "Задача 6. Переключение контекста"
TOPIC = "Планирование процессов"
CONDITION = """Процессор выполняет 5 процессов. Каждый процесс требует 8 мс CPU-времени.
Переключение контекста занимает 0,5 мс. Используется Round Robin с квантом 2 мс.
Требуется: определить количество квантов, рассчитать затраты на
переключение контекста, определить общую продолжительность выполнения,
рассчитать долю полезного времени CPU."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
N_PROCESSES = 5
CPU_TIME = 8          # мс на каждый процесс
SWITCH_COST = 0.5     # мс на одно переключение контекста
QUANTUM = 2           # мс
# ==========================================

import math
from collections import deque


def fmt(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def simulate():
    """Моделируем Round Robin и считаем, сколько раз процессор
    действительно переключался с одного процесса на другой."""
    queue = deque((f"P{i + 1}", CPU_TIME) for i in range(N_PROCESSES))
    order = []
    while queue:
        name, left = queue.popleft()
        order.append(name)
        left -= min(QUANTUM, left)
        if left > 0:
            queue.append((name, left))
    switches = sum(1 for a, b in zip(order, order[1:]) if a != b)
    return order, switches


def main():
    print(TITLE, "\n")
    per_process = math.ceil(CPU_TIME / QUANTUM)
    total_quanta = per_process * N_PROCESSES
    print("1) Количество квантов")
    print(f"   На один процесс: ceil({CPU_TIME} / {QUANTUM}) = {per_process}")
    print(f"   Всего: {per_process} x {N_PROCESSES} = {total_quanta} квантов")

    order, switches = simulate()
    print("\n   Порядок квантов:", " ".join(order))

    useful = CPU_TIME * N_PROCESSES
    overhead = switches * SWITCH_COST
    total = useful + overhead
    print("\n2) Затраты на переключение контекста")
    print(f"   Переключений между квантами: {switches} (после последнего кванта переключать некуда)")
    print(f"   Затраты: {switches} x {fmt(SWITCH_COST)} = {fmt(overhead)} мс")

    print("\n3) Общая продолжительность")
    print(f"   Полезная работа: {N_PROCESSES} x {CPU_TIME} = {useful} мс")
    print(f"   Итого: {useful} + {fmt(overhead)} = {fmt(total)} мс")

    print("\n4) Доля полезного времени CPU")
    print(f"   {useful} / {fmt(total)} x 100% = {useful / total * 100:.2f}%")

    alt_overhead = (switches + 1) * SWITCH_COST
    alt_total = useful + alt_overhead
    print("\nВариант: если считать и переключение перед самым первым процессом,")
    print(f"   переключений {switches + 1}, затраты {fmt(alt_overhead)} мс, итого {fmt(alt_total)} мс,")
    print(f"   доля полезного времени {useful / alt_total * 100:.2f}%.")
    print("\nВывод: чем меньше квант, тем больше переключений и тем больше времени")
    print("процессор тратит впустую. Квант должен быть намного больше времени переключения.")


if __name__ == "__main__":
    main()
