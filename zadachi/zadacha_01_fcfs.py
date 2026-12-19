TITLE = "Задача 1. Алгоритм FCFS"
TOPIC = "Планирование процессов"
CONDITION = """В системе выполняются четыре процесса:
P1 — поступает в 0, выполняется 6
P2 — поступает в 1, выполняется 4
P3 — поступает в 2, выполняется 3
P4 — поступает в 4, выполняется 2
Требуется: построить диаграмму Ганта, рассчитать время ожидания
и время оборота каждого процесса, найти среднее время ожидания."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
# (имя, время поступления, время выполнения)
PROCESSES = [
    ("P1", 0, 6),
    ("P2", 1, 4),
    ("P3", 2, 3),
    ("P4", 4, 2),
]
# ==========================================


def fmt(x):
    """Красиво печатает число: 5.50 -> 5.5, 6.00 -> 6."""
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
    """slices — список (имя, начало, конец)."""
    bar, marks = "|", str(slices[0][1])
    for name, start, end in slices:
        bar += name.center(max(len(name) + 2, (end - start) * 2)) + "|"
        marks = marks.ljust(len(bar) - 1) + str(end)
    print(bar)
    print(marks)


def fcfs(processes):
    order = sorted(processes, key=lambda p: p[1])  # по времени поступления
    time = 0
    slices, results = [], []
    for name, arrival, burst in order:
        if time < arrival:  # процессор простаивает, пока процесс не пришёл
            slices.append(("--", time, arrival))
            time = arrival
        start, finish = time, time + burst
        slices.append((name, start, finish))
        turnaround = finish - arrival      # время оборота
        waiting = turnaround - burst       # время ожидания
        results.append((name, arrival, burst, start, finish, waiting, turnaround))
        time = finish
    return slices, results


def main():
    print(TITLE)
    print("FCFS (First Come, First Served): процессы выполняются строго в порядке")
    print("поступления и не прерываются, пока не закончатся.\n")

    slices, results = fcfs(PROCESSES)
    print("Диаграмма Ганта:")
    print_gantt(slices)
    print()
    print_table(["Процесс", "Поступление", "Выполнение", "Начало", "Конец", "Ожидание", "Оборот"], results)

    print("\nФормулы:")
    print("  Время оборота  = Конец - Поступление")
    print("  Время ожидания = Время оборота - Время выполнения")

    n = len(results)
    waits = [r[5] for r in results]
    turns = [r[6] for r in results]
    print(f"\nСреднее время ожидания = ({' + '.join(map(str, waits))}) / {n} = {fmt(sum(waits) / n)}")
    print(f"Среднее время оборота  = ({' + '.join(map(str, turns))}) / {n} = {fmt(sum(turns) / n)}")


if __name__ == "__main__":
    main()
