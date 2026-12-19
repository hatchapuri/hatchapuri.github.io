TITLE = "Задача 21. Сравнение FIFO и LRU"
TOPIC = "Память"
CONDITION = """Последовательность: 1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5. Количество кадров — 3.
Требуется выполнить моделирование FIFO и LRU, сравнить количество промахов
страниц и сделать вывод об эффективности алгоритмов."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
FRAMES = 3
REFERENCES = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
# ==========================================


def simulate(refs, n_frames, policy):
    frames, loaded, last_used, history = [], {}, {}, []
    for t, page in enumerate(refs):
        fault = page not in frames
        if fault:
            if len(frames) < n_frames:
                frames.append(page)
            else:
                if policy == "FIFO":
                    victim = min(frames, key=lambda p: loaded[p])     # загружена раньше всех
                else:
                    victim = min(frames, key=lambda p: last_used[p])  # дольше всех не нужна
                frames[frames.index(victim)] = page
            loaded[page] = t
        last_used[page] = t
        history.append((list(frames), fault))
    return history


def print_page_table(title, refs, history, n_frames):
    w = 3
    print(title)
    print("Обращение " + "".join(f"{r:>{w}}" for r in refs))
    for k in range(n_frames):
        print(f"Кадр {k + 1}    " + "".join(
            f"{fr[k] if k < len(fr) else '':>{w}}" for fr, _ in history))
    print("Результат " + "".join(f"{'F' if f else '+':>{w}}" for _, f in history))
    faults = sum(f for _, f in history)
    print(f"Промахов: {faults} из {len(refs)}\n")
    return faults


def main():
    print(TITLE, "\n")
    f_fifo = print_page_table(f"FIFO, {FRAMES} кадра:", REFERENCES, simulate(REFERENCES, FRAMES, "FIFO"), FRAMES)
    f_lru = print_page_table(f"LRU, {FRAMES} кадра:", REFERENCES, simulate(REFERENCES, FRAMES, "LRU"), FRAMES)

    print(f"Итог: FIFO — {f_fifo} промахов, LRU — {f_lru} промахов.")
    if f_lru < f_fifo:
        print("На этой последовательности LRU эффективнее.")
    elif f_lru > f_fifo:
        print("На этой последовательности FIFO оказался лучше: обращения повторяются")
        print("по кругу, и LRU выгружает как раз ту страницу, которая скоро понадобится.")
    else:
        print("На этой последовательности алгоритмы равны.")

    f4 = sum(f for _, f in simulate(REFERENCES, FRAMES + 1, "FIFO"))
    print(f"\nДополнительно: FIFO с {FRAMES + 1} кадрами даёт {f4} промахов.")
    if f4 > f_fifo:
        print("Кадров стало больше, а промахов тоже больше — это аномалия Белади.")
        print("Она возможна у FIFO, но невозможна у LRU (LRU — стековый алгоритм).")

    print("\nВывод: в реальных программах обращения обычно локальны (недавно")
    print("использованная страница скоро понадобится снова), поэтому LRU в среднем")
    print("даёт меньше промахов, чем FIFO, и не страдает от аномалии Белади.")
    print("Зато LRU сложнее: нужно помнить время последнего обращения к каждой странице.")


if __name__ == "__main__":
    main()
