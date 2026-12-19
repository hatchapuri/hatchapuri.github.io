TITLE = "Задача 22. Фрагментация памяти"
TOPIC = "Память"
CONDITION = """Общий объём оперативной памяти — 1024 МБ.
Свободные блоки: 100 МБ, 250 МБ, 80 МБ, 300 МБ.
Поступают запросы: 70 МБ, 200 МБ, 90 МБ, 240 МБ.
Требуется распределить память с использованием First Fit и Best Fit.
Сравнить результаты и определить остатки свободной памяти."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
BLOCKS = [100, 250, 80, 300]     # свободные блоки, МБ
REQUESTS = [70, 200, 90, 240]    # запросы, МБ
# ==========================================


def allocate(blocks, requests, strategy):
    free = list(blocks)
    print(f"=== {strategy} ===")
    print(f"Свободные блоки: {free}")
    failed = []
    for req in requests:
        fits = [i for i, size in enumerate(free) if size >= req]
        if not fits:
            print(f"  {req} МБ: НЕТ подходящего блока (свободно {free}) — запрос не выполнен")
            failed.append(req)
            continue
        if strategy == "First Fit":
            i = fits[0]                                  # первый подходящий
        elif strategy == "Best Fit":
            i = min(fits, key=lambda k: free[k])          # самый маленький подходящий
        else:
            i = max(fits, key=lambda k: free[k])          # Worst Fit: самый большой
        print(f"  {req} МБ -> блок {i + 1} ({free[i]} МБ), остаток {free[i] - req} МБ")
        free[i] -= req
    print(f"Остатки по блокам: {free}  всего свободно {sum(free)} МБ")
    if failed:
        print(f"Не размещены: {failed} МБ — хотя суммарно свободно {sum(free)} МБ,")
        print("одного непрерывного куска нужного размера нет (внешняя фрагментация).")
    print()
    return free, failed


def main():
    print(TITLE, "\n")
    print("First Fit — берём первый блок, в который помещается запрос.")
    print("Best Fit  — берём самый маленький блок, в который помещается запрос.\n")
    results = {s: allocate(BLOCKS, REQUESTS, s) for s in ("First Fit", "Best Fit")}

    print("Сравнение:")
    for s, (free, failed) in results.items():
        status = "все запросы размещены" if not failed else f"не размещено: {failed}"
        print(f"  {s:<10}: {status}; остатки {free}")
    print("\nВывод: Best Fit оставляет маленькие остатки и сохраняет крупные блоки")
    print("для больших запросов. First Fit быстрее (не просматривает все блоки), но")
    print("может «разрезать» крупный блок под маленький запрос, и потом большому")
    print("запросу места не хватит. Минус Best Fit: остаются мелкие «обрезки»,")
    print("которые трудно использовать (внешняя фрагментация).")

    print("\nДополнительно (Worst Fit — самый большой блок):\n")
    allocate(BLOCKS, REQUESTS, "Worst Fit")


if __name__ == "__main__":
    main()
