TITLE = "Задача 29. Алгоритм SSTF"
TOPIC = "Диски"
CONDITION = """Использовать ту же очередь запросов (82, 170, 43, 140, 24, 16, 190)
и начальную позицию 50.
Требуется: построить порядок обработки запросов; рассчитать суммарное
перемещение головки; сравнить результат с FCFS; объяснить проблему
голодания запросов."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
START = 50
REQUESTS = [82, 170, 43, 140, 24, 16, 190]
# ==========================================


def fcfs_total(start, requests):
    total, pos = 0, start
    for r in requests:
        total += abs(r - pos)
        pos = r
    return total


def main():
    print(TITLE)
    print("SSTF (Shortest Seek Time First): каждый раз обслуживается запрос,")
    print("ближайший к текущему положению головки.\n")
    left = list(REQUESTS)
    pos, total, order, steps = START, 0, [], []
    while left:
        nearest = min(left, key=lambda r: abs(r - pos))
        move = abs(nearest - pos)
        others = ", ".join(f"{r}:{abs(r - pos)}" for r in sorted(left))
        print(f"  головка на {pos:>3}; расстояния {{{others}}} -> ближайший {nearest} ({move})")
        total += move
        steps.append(str(move))
        order.append(nearest)
        left.remove(nearest)
        pos = nearest

    print(f"\n1) Порядок обработки: {START} -> " + " -> ".join(map(str, order)))
    print(f"2) Суммарное перемещение: {' + '.join(steps)} = {total} цилиндров")

    f = fcfs_total(START, REQUESTS)
    print(f"\n3) Сравнение: FCFS = {f}, SSTF = {total}.")
    print(f"   SSTF короче на {f - total} цилиндров (в {f / total:.2f} раза).")

    print("\n4) Голодание запросов: если всё время приходят новые запросы рядом с")
    print("   головкой, SSTF будет обслуживать их, а дальний запрос (например, 190)")
    print("   может ждать бесконечно долго. Решение — алгоритмы SCAN / C-SCAN")
    print("   («лифт»): головка движется до края в одном направлении и обслуживает")
    print("   всё по пути, поэтому каждый запрос гарантированно дождётся.")


if __name__ == "__main__":
    main()
