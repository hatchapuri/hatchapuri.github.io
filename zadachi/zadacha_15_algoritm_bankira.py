TITLE = "Задача 15. Алгоритм банкира"
TOPIC = "Тупики"
CONDITION = """Три процесса и три типа ресурсов (A, B, C).
Allocation: P1 (1,0,1), P2 (1,1,0), P3 (1,0,1)
Maximum:    P1 (2,1,1), P2 (1,2,1), P3 (3,1,2)
Available = (1,1,1).
Требуется вычислить Need, определить безопасное состояние и найти
безопасную последовательность процессов."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
PROCESSES = ["P1", "P2", "P3"]
ALLOCATION = [[1, 0, 1], [1, 1, 0], [1, 0, 1]]
MAXIMUM = [[2, 1, 1], [1, 2, 1], [3, 1, 2]]
AVAILABLE = [1, 1, 1]
# ==========================================


def vec(v):
    return "(" + ",".join(map(str, v)) + ")"


def main():
    print(TITLE, "\n")

    need = [[m - a for m, a in zip(mx, al)] for mx, al in zip(MAXIMUM, ALLOCATION)]
    print("1) Need = Maximum - Allocation")
    for name, mx, al, nd in zip(PROCESSES, MAXIMUM, ALLOCATION, need):
        print(f"   {name}: {vec(mx)} - {vec(al)} = {vec(nd)}")

    print(f"\n2) Проверка безопасности. Work = Available = {vec(AVAILABLE)}")
    work = list(AVAILABLE)
    finish = [False] * len(PROCESSES)
    sequence = []
    progress = True
    while progress:
        progress = False
        for i, name in enumerate(PROCESSES):
            if finish[i]:
                continue
            ok = all(n <= w for n, w in zip(need[i], work))
            print(f"   {name}: Need {vec(need[i])} <= Work {vec(work)}? {'да' if ok else 'нет'}")
            if ok:
                work = [w + a for w, a in zip(work, ALLOCATION[i])]
                finish[i] = True
                sequence.append(name)
                print(f"      {name} завершается и возвращает ресурсы: Work = {vec(work)}")
                progress = True

    print()
    if all(finish):
        print("3) Все процессы могут завершиться — состояние БЕЗОПАСНОЕ.")
        print(f"   Безопасная последовательность: <{', '.join(sequence)}>")
    else:
        stuck = [p for p, f in zip(PROCESSES, finish) if not f]
        print("3) Состояние НЕБЕЗОПАСНОЕ: не могут завершиться", ", ".join(stuck))
    print("\nСмысл: банкир выдаёт ресурсы, только если после выдачи остаётся")
    print("хотя бы один порядок, в котором все процессы смогут завершиться.")


if __name__ == "__main__":
    main()
