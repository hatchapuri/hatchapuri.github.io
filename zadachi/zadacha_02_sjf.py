TITLE = "Задача 2. Алгоритм SJF"
TOPIC = "Планирование процессов"
CONDITION = """Пять процессов поступают одновременно:
P1 — 8, P2 — 3, P3 — 6, P4 — 2, P5 — 4 (время выполнения).
Требуется реализовать неприоритетный (невытесняющий) SJF, построить
диаграмму Ганта и определить среднее время ожидания и оборота."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
# (имя, время поступления, время выполнения)
PROCESSES = [
    ("P1", 0, 8),
    ("P2", 0, 3),
    ("P3", 0, 6),
    ("P4", 0, 2),
    ("P5", 0, 4),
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


def sjf(processes):
    """Невытесняющий SJF: из пришедших процессов берём самый короткий
    и выполняем его до конца."""
    left = list(processes)
    time = 0
    slices, results = [], []
    while left:
        ready = [p for p in left if p[1] <= time]
        if not ready:  # никто ещё не пришёл — простой до ближайшего поступления
            next_arrival = min(p[1] for p in left)
            slices.append(("--", time, next_arrival))
            time = next_arrival
            continue
        p = min(ready, key=lambda p: (p[2], p[1]))  # самый короткий, при равенстве — пришедший раньше
        name, arrival, burst = p
        start, finish = time, time + burst
        slices.append((name, start, finish))
        results.append((name, arrival, burst, start, finish, start - arrival, finish - arrival))
        time = finish
        left.remove(p)
    return slices, results


def main():
    print(TITLE)
    print("SJF (Shortest Job First): каждый раз выбирается процесс с самым коротким")
    print("временем выполнения. Невытесняющий — начатый процесс не прерывается.\n")

    slices, results = sjf(PROCESSES)
    print("Порядок выполнения:", " -> ".join(s[0] for s in slices if s[0] != "--"))
    print("\nДиаграмма Ганта:")
    print_gantt(slices)
    print()
    results.sort(key=lambda r: r[0])
    print_table(["Процесс", "Поступление", "Выполнение", "Начало", "Конец", "Ожидание", "Оборот"], results)

    n = len(results)
    waits = [r[5] for r in results]
    turns = [r[6] for r in results]
    print("\nОжидание = Начало - Поступление;  Оборот = Конец - Поступление")
    print(f"Среднее время ожидания = ({' + '.join(map(str, waits))}) / {n} = {fmt(sum(waits) / n)}")
    print(f"Среднее время оборота  = ({' + '.join(map(str, turns))}) / {n} = {fmt(sum(turns) / n)}")
    print("\nВывод: SJF даёт минимальное среднее время ожидания среди невытесняющих")
    print("алгоритмов, но длинные процессы могут долго ждать (голодание).")


if __name__ == "__main__":
    main()
