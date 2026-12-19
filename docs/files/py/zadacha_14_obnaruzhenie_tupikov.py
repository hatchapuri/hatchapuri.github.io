TITLE = "Задача 14. Обнаружение тупиков"
TOPIC = "Тупики"
CONDITION = """Три процесса и три типа ресурсов (A, B, C).
P1: Allocation (1,0,1), Request (0,1,0)
P2: Allocation (0,1,0), Request (1,0,1)
P3: Allocation (1,0,0), Request (0,0,1)
Доступные ресурсы: Available = (0,0,0).
Требуется применить алгоритм обнаружения тупиков и определить,
возможно ли завершение всех процессов."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
PROCESSES = ["P1", "P2", "P3"]
ALLOCATION = [[1, 0, 1], [0, 1, 0], [1, 0, 0]]   # сколько уже выделено
REQUEST = [[0, 1, 0], [1, 0, 1], [0, 0, 1]]      # сколько ещё запрошено сейчас
AVAILABLE = [0, 0, 0]
# ==========================================


def vec(v):
    return "(" + ",".join(map(str, v)) + ")"


def detect(processes, allocation, request, available):
    work = list(available)
    # процесс без выделенных ресурсов не может участвовать в тупике
    finish = [all(x == 0 for x in a) for a in allocation]
    order = []
    print(f"Начало: Work = Available = {vec(work)}\n")
    changed = True
    while changed:
        changed = False
        for i, name in enumerate(processes):
            if finish[i]:
                continue
            fits = all(r <= w for r, w in zip(request[i], work))
            print(f"  {name}: Request {vec(request[i])} <= Work {vec(work)}? {'да' if fits else 'нет'}")
            if fits:
                # процесс получает ресурсы, завершается и возвращает всё, что держал
                work = [w + a for w, a in zip(work, allocation[i])]
                finish[i] = True
                order.append(name)
                print(f"     {name} завершается, Work = Work + Allocation = {vec(work)}")
                changed = True
    return finish, order


def main():
    print(TITLE)
    print("Алгоритм: ищем процесс, чей запрос можно удовлетворить из Work;")
    print("он завершится и вернёт ресурсы. Повторяем, пока есть такие процессы.\n")
    print(f"{'Процесс':<8} {'Allocation':<12} {'Request':<10}")
    for name, a, r in zip(PROCESSES, ALLOCATION, REQUEST):
        print(f"{name:<8} {vec(a):<12} {vec(r):<10}")
    print()

    finish, order = detect(PROCESSES, ALLOCATION, REQUEST, AVAILABLE)
    stuck = [p for p, f in zip(PROCESSES, finish) if not f]
    print()
    if stuck:
        print(f"Процессы {', '.join(stuck)} не могут завершиться — они в ТУПИКЕ (deadlock).")
        if order:
            print(f"Смогли завершиться: {', '.join(order)}.")
        print("Ответ: завершение всех процессов НЕВОЗМОЖНО.")
        print("\nПочему: каждый оставшийся процесс ждёт ресурс, который держат другие:")
        names = "ABCDEFGH"
        for i, p in enumerate(PROCESSES):
            if finish[i]:
                continue
            waits = []
            for j, r in enumerate(REQUEST[i]):
                if r > 0:
                    holders = [PROCESSES[k] for k in range(len(PROCESSES))
                               if k != i and not finish[k] and ALLOCATION[k][j] > 0]
                    waits.append(f"{names[j]} (держит {', '.join(holders) or 'никто'})")
            print(f"  {p} ждёт {', '.join(waits)}")
        print("Образуется цикл ожидания, а свободных ресурсов не хватает.")
        print("Выход: прервать один из процессов и забрать его ресурсы,")
        print("либо отобрать ресурс принудительно с откатом процесса.")
    else:
        print(f"Тупика нет. Порядок завершения: {' -> '.join(order)}.")


if __name__ == "__main__":
    main()
