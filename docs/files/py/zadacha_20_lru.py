TITLE = "Задача 20. Алгоритм LRU"
TOPIC = "Память"
CONDITION = """Количество кадров — 3.
Последовательность: 2, 3, 2, 1, 5, 2, 4, 5, 3, 2
Требуется реализовать алгоритм LRU, построить таблицу замещения страниц
и определить количество page faults."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
FRAMES = 3
REFERENCES = [2, 3, 2, 1, 5, 2, 4, 5, 3, 2]
# ==========================================


def print_page_table(refs, history, n_frames):
    w = 3
    print("Обращение " + "".join(f"{r:>{w}}" for r in refs))
    print("-" * (10 + w * len(refs)))
    for k in range(n_frames):
        row = ""
        for frames, _, _ in history:
            row += f"{frames[k] if k < len(frames) else '':>{w}}"
        print(f"Кадр {k + 1}    " + row)
    print("-" * (10 + w * len(refs)))
    print("Результат " + "".join(f"{'F' if fault else '+':>{w}}" for _, fault, _ in history))
    print("Выгружена " + "".join(f"{v if v is not None else '':>{w}}" for _, _, v in history))


def lru(refs, n_frames):
    frames = []
    last_used = {}       # страница -> момент последнего обращения
    history = []
    for t, page in enumerate(refs):
        victim = None
        if page in frames:
            fault = False
        else:
            fault = True
            if len(frames) < n_frames:
                frames.append(page)
            else:
                victim = min(frames, key=lambda p: last_used[p])   # дольше всех не использовалась
                frames[frames.index(victim)] = page
        last_used[page] = t
        history.append((list(frames), fault, victim))
    return history


def main():
    print(TITLE)
    print("LRU (Least Recently Used): выгружается страница, к которой дольше всех")
    print("не обращались.\n")
    history = lru(REFERENCES, FRAMES)
    print_page_table(REFERENCES, history, FRAMES)
    faults = sum(f for _, f, _ in history)
    print("\nF — промах (page fault), + — попадание")
    print(f"\nPage faults: {faults}")
    print(f"Попаданий:   {len(REFERENCES) - faults}")
    print(f"Процент промахов: {faults / len(REFERENCES) * 100:.1f}%")


if __name__ == "__main__":
    main()
