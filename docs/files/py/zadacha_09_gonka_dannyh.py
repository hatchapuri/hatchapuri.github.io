TITLE = "Задача 9. Гонка данных (Race Condition)"
TOPIC = "Синхронизация"
THREADS = True
CONDITION = """Два потока одновременно увеличивают общую переменную counter на 1000 единиц
каждый. Начальное значение counter = 0.
Требуется: объяснить, почему результат может оказаться меньше 2000;
реализовать программу с двумя потоками; исправить проблему с помощью
Mutex или Lock; проверить правильность результата."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
ITERATIONS = 1000   # сколько раз каждый поток увеличивает counter
RUNS = 5            # сколько раз повторить опыт
# ==========================================

import threading
import time

counter = 0
lock = threading.Lock()


def unsafe_worker():
    global counter
    for _ in range(ITERATIONS):
        value = counter        # 1) прочитать
        time.sleep(0)          # здесь ОС может переключиться на другой поток
        counter = value + 1    # 2) записать — можем затереть чужое увеличение


def safe_worker():
    global counter
    for _ in range(ITERATIONS):
        with lock:             # только один поток внутри критической секции
            value = counter
            time.sleep(0)
            counter = value + 1


def run(worker):
    global counter
    counter = 0
    threads = [threading.Thread(target=worker) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()               # ждём оба потока
    return counter


def main():
    print(TITLE)
    expected = 2 * ITERATIONS
    print(f"Ожидаемый результат: 2 x {ITERATIONS} = {expected}\n")

    print("1) Без синхронизации:")
    for i in range(1, RUNS + 1):
        result = run(unsafe_worker)
        print(f"   запуск {i}: counter = {result}  потеряно {expected - result}")

    print("\nПочему меньше 2000: counter += 1 — это три шага: прочитать, прибавить,")
    print("записать. Пример: оба потока прочитали 5, оба записали 6 — одно")
    print("увеличение пропало. Это и есть гонка данных.")
    print("(time.sleep(0) между чтением и записью только делает переключение")
    print("потоков частым, чтобы ошибку было видно при каждом запуске.)")

    print("\n2) С Lock (mutex):")
    ok = True
    for i in range(1, RUNS + 1):
        result = run(safe_worker)
        ok = ok and result == expected
        print(f"   запуск {i}: counter = {result}")

    print("\n3) Проверка:", "все результаты равны", expected, "— ВЕРНО" if ok else "— ОШИБКА")
    print("Lock делает «прочитать-прибавить-записать» неделимой операцией:")
    print("пока один поток внутри, второй ждёт на входе.")


if __name__ == "__main__":
    main()
