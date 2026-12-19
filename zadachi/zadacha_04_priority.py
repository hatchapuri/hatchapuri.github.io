TITLE = "Задача 4. Приоритетное планирование"
TOPIC = "Планирование процессов"
CONDITION = """P1 — выполнение 5, приоритет 3
P2 — выполнение 4, приоритет 1
P3 — выполнение 7, приоритет 4
P4 — выполнение 2, приоритет 2
Чем меньше число, тем выше приоритет. Все процессы поступают одновременно.
Требуется реализовать невытесняющее (непереключаемое) приоритетное
планирование и определить порядок выполнения и среднее время ожидания."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
# (имя, время поступления, время выполнения, приоритет)
PROCESSES = [
    ("P1", 0, 5, 3),
    ("P2", 0, 4, 1),
    ("P3", 0, 7, 4),
    ("P4", 0, 2, 2),
]
# ==========================================


def fmt(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def print_table(headers, rows):
    rows = [[str(c) for c in r] for r in rows]
    widths = [max(len(str(h)), *(len(r[i]) for r in rows)) for i, h in enumerate(headers)]
    line = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    print(line)
    print("| " + " | ".join(str(h).ljust(w) for h, w in zip(headers, widths)) + " |")
    print(line)
    for r in rows:
        print("| " + " | ".join(c.ljust(w) for c, w in zip(r, widths)) + " |")
    print(line)


def print_gantt(slices):
    bar, marks = "|", str(slices[0][1])
    for name, start, end in slices:
        bar += name.center(max(len(name) + 2, (end - start) * 2)) + "|"
        marks = marks.ljust(len(bar) - 1) + str(end)
    print(bar)
    print(marks)


def priority_scheduling(processes):
    left = list(processes)
    time = 0
    slices, results = [], []
    while left:
        ready = [p for p in left if p[1] <= time]
        if not ready:
            nxt = min(p[1] for p in left)
            slices.append(("--", time, nxt))
            time = nxt
            continue
        p = min(ready, key=lambda p: (p[3], p[1]))  # меньшее число = выше приоритет
        name, arrival, burst, prio = p
        slices.append((name, time, time + burst))
        results.append((name, prio, burst, time, time + burst, time - arrival))
        time += burst
        left.remove(p)
    return slices, results


def main():
    print(TITLE)
    print("Каждый раз выбирается процесс с наивысшим приоритетом (наименьшим числом).")
    print("Невытесняющее: начатый процесс работает до конца.\n")

    slices, results = priority_scheduling(PROCESSES)
    print("Порядок выполнения:", " -> ".join(r[0] for r in results))
    print("\nДиаграмма Ганта:")
    print_gantt(slices)
    print()
    print_table(["Процесс", "Приоритет", "Выполнение", "Начало", "Конец", "Ожидание"], results)

    waits = [r[5] for r in results]
    print(f"\nСреднее время ожидания = ({' + '.join(map(str, waits))}) / {len(results)} = "
          f"{fmt(sum(waits) / len(results))}")
    print("\nПроблема: процессы с низким приоритетом могут ждать бесконечно (голодание).")
    print("Решение — старение (aging): приоритет ждущего процесса постепенно повышается.")


if __name__ == "__main__":
    main()
