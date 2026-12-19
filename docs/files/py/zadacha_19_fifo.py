TITLE = "Задача 19. Алгоритм FIFO"
TOPIC = "Память"
CONDITION = """Количество кадров оперативной памяти — 3.
Последовательность обращений: 1, 2, 3, 1, 4, 2, 5, 1, 2, 3, 4
Требуется: построить таблицу загрузки страниц; определить количество
page faults; определить количество попаданий в память; рассчитать процент промахов."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
FRAMES = 3
REFERENCES = [1, 2, 3, 1, 4, 2, 5, 1, 2, 3, 4]
# ==========================================


def print_page_table(refs, history, n_frames):
    """Таблица: столбец — обращение, строки — кадры, внизу F (промах) или + (попадание)."""
    w = 3
    print("Обращение " + "".join(f"{r:>{w}}" for r in refs))
    print("-" * (10 + w * len(refs)))
    for k in range(n_frames):
        row = ""
        for frames, _ in history:
            row += f"{frames[k] if k < len(frames) else '':>{w}}"
        print(f"Кадр {k + 1}    " + row)
    print("-" * (10 + w * len(refs)))
    print("Результат " + "".join(f"{'F' if fault else '+':>{w}}" for _, fault in history))


def fifo(refs, n_frames):
    frames = []          # содержимое кадров
    queue = []           # порядок загрузки: первой выгружается самая старая
    history = []
    for page in refs:
        if page in frames:
            history.append((list(frames), False))      # попадание
            continue
        if len(frames) < n_frames:
            frames.append(page)
        else:
            victim = queue.pop(0)                      # самая давно загруженная
            frames[frames.index(victim)] = page
        queue.append(page)
        history.append((list(frames), True))           # промах (page fault)
    return history


def main():
    print(TITLE)
    print("FIFO: при нехватке места выгружается страница, загруженная раньше всех.\n")
    history = fifo(REFERENCES, FRAMES)
    print_page_table(REFERENCES, history, FRAMES)
    faults = sum(f for _, f in history)
    hits = len(REFERENCES) - faults
    print("\nF — промах (page fault), + — попадание")
    print(f"\nPage faults: {faults}")
    print(f"Попаданий:   {hits}")
    print(f"Процент промахов: {faults} / {len(REFERENCES)} x 100% = {faults / len(REFERENCES) * 100:.1f}%")


if __name__ == "__main__":
    main()
