TITLE = "Задача 3. Round Robin"
TOPIC = "Планирование процессов"
CONDITION = """Даны процессы P1, P2, P3, P4 с длительностью выполнения 7, 5, 4 и 6 мс.
Все процессы поступают в момент времени 0. Квант времени равен 2 мс.
Требуется: построить диаграмму выполнения, определить количество
переключений контекста, рассчитать время завершения процессов,
найти среднее время ожидания."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
# (имя, время поступления, время выполнения)
PROCESSES = [
    ("P1", 0, 7),
    ("P2", 0, 5),
    ("P3", 0, 4),
    ("P4", 0, 6),
]
QUANTUM = 2
# ==========================================

from collections import deque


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
    merged = []  # подряд идущие кванты одного процесса рисуем одним блоком
    for s in slices:
        if merged and merged[-1][0] == s[0] and merged[-1][2] == s[1]:
            merged[-1] = (s[0], merged[-1][1], s[2])
        else:
            merged.append(s)
    slices = merged
    bar, marks = "|", str(slices[0][1])
    for name, start, end in slices:
        bar += name.center(max(len(name) + 2, (end - start) * 2)) + "|"
        marks = marks.ljust(len(bar) - 1) + str(end)
    print(bar)
    print(marks)


def round_robin(processes, quantum):
    pending = sorted(processes, key=lambda p: p[1])   # ещё не пришедшие
    remaining = {p[0]: p[2] for p in processes}
    queue = deque()
    time, slices, finish = 0, [], {}

    def admit(t):  # ставим в очередь всех, кто пришёл к моменту t
        while pending and pending[0][1] <= t:
            queue.append(pending.pop(0)[0])

    admit(time)
    while queue or pending:
        if not queue:  # простой
            slices.append(("--", time, pending[0][1]))
            time = pending[0][1]
            admit(time)
            continue
        name = queue.popleft()
        run = min(quantum, remaining[name])
        slices.append((name, time, time + run))
        time += run
        remaining[name] -= run
        admit(time)  # новые процессы встают в очередь раньше прерванного
        if remaining[name] > 0:
            queue.append(name)
        else:
            finish[name] = time
    return slices, finish


def main():
    print(TITLE)
    print(f"Round Robin: процессы по очереди получают квант {QUANTUM} мс. Не успел —")
    print("встаёт в конец очереди.\n")

    slices, finish = round_robin(PROCESSES, QUANTUM)
    print("Диаграмма выполнения (Ганта):")
    print_gantt(slices)

    work = [s for s in slices if s[0] != "--"]
    switches = sum(1 for a, b in zip(work, work[1:]) if a[0] != b[0])
    print(f"\nВсего квантов (отрезков): {len(work)}")
    print(f"Переключений контекста (смена процесса на процессоре): {switches}")
    print("  (первую загрузку процесса в момент 0 не считаем; если её считать — "
          f"{switches + 1})")

    rows = []
    for name, arrival, burst in PROCESSES:
        turnaround = finish[name] - arrival
        rows.append((name, burst, finish[name], turnaround, turnaround - burst))
    print()
    print_table(["Процесс", "Выполнение", "Завершение", "Оборот", "Ожидание"], rows)
    print("Ожидание = Завершение - Поступление - Выполнение")

    waits = [r[4] for r in rows]
    print(f"\nСреднее время ожидания = ({' + '.join(map(str, waits))}) / {len(rows)} = "
          f"{fmt(sum(waits) / len(rows))} мс")


if __name__ == "__main__":
    main()
