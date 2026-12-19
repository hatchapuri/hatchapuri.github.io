TITLE = "Задача 5. Сравнение алгоритмов планирования"
TOPIC = "Планирование процессов"
CONDITION = """Процессы (все поступают в момент 0):
P1 — 10, P2 — 2, P3 — 5, P4 — 3 (время выполнения, мс).
Сравнить FCFS, SJF и Round Robin с квантом 3 мс.
Определить, какой алгоритм обеспечивает минимальное среднее время
ожидания и какой лучше подходит для интерактивной системы."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
PROCESSES = [("P1", 10), ("P2", 2), ("P3", 5), ("P4", 3)]   # (имя, время выполнения)
QUANTUM = 3
# ==========================================

from collections import deque


def fmt(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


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


def run_in_order(order):
    """Выполняет процессы целиком в заданном порядке (FCFS и SJF)."""
    time, slices = 0, []
    for name, burst in order:
        slices.append((name, time, time + burst))
        time += burst
    return slices


def round_robin(processes, quantum):
    queue = deque(processes)
    remaining = dict(processes)
    time, slices = 0, []
    while queue:
        name, _ = queue.popleft()
        run = min(quantum, remaining[name])
        slices.append((name, time, time + run))
        time += run
        remaining[name] -= run
        if remaining[name] > 0:
            queue.append((name, remaining[name]))
    return slices


def stats(slices, processes):
    """Для каждого процесса: ожидание = завершение - выполнение (все пришли в 0),
    отклик = момент первого запуска."""
    burst = dict(processes)
    finish, first = {}, {}
    for name, start, end in slices:
        first.setdefault(name, start)
        finish[name] = end
    wait = {n: finish[n] - burst[n] for n in burst}
    return wait, first


def main():
    print(TITLE, "\n")
    algorithms = {
        "FCFS": run_in_order(PROCESSES),
        "SJF": run_in_order(sorted(PROCESSES, key=lambda p: p[1])),
        f"RR (q={QUANTUM})": round_robin(PROCESSES, QUANTUM),
    }
    summary = {}
    for title, slices in algorithms.items():
        wait, first = stats(slices, PROCESSES)
        avg_w = sum(wait.values()) / len(wait)
        avg_r = sum(first.values()) / len(first)
        summary[title] = (avg_w, avg_r)
        print(f"=== {title} ===")
        print_gantt(slices)
        print("Ожидание: " + ", ".join(f"{n}={w}" for n, w in wait.items()) +
              f"  -> среднее {fmt(avg_w)} мс")
        print("Отклик (первый запуск): " + ", ".join(f"{n}={r}" for n, r in first.items()) +
              f"  -> среднее {fmt(avg_r)} мс\n")

    print("Сводка:")
    print(f"  {'Алгоритм':<10} {'Ср. ожидание':>13} {'Ср. отклик':>11}")
    for title, (w, r) in summary.items():
        print(f"  {title:<10} {fmt(w):>13} {fmt(r):>11}")

    best_wait = min(summary, key=lambda t: summary[t][0])
    best_resp = min(summary, key=lambda t: summary[t][1])
    print(f"\nМинимальное среднее время ожидания: {best_wait}.")
    print(f"Минимальное среднее время отклика: {best_resp}.")
    print("\nВывод: SJF минимизирует среднее ожидание, но требует знать длительность")
    print("заранее и может «голодать» длинные процессы. Для интерактивной системы лучше")
    print("Round Robin: каждый процесс быстро получает процессор (малое время отклика),")
    print("и ни один процесс не захватывает процессор надолго.")


if __name__ == "__main__":
    main()
