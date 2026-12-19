TITLE = "Задача 12. Producer–Consumer"
TOPIC = "Синхронизация"
THREADS = True
CONDITION = """Производитель формирует 10 чисел и помещает их в буфер размером 3.
Потребитель извлекает числа и вычисляет их сумму.
Требуется реализовать программу с использованием семафоров empty, full и mutex."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
NUMBERS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]   # что производит производитель
BUFFER_SIZE = 3
# ==========================================

import random
import threading
import time

buffer = []
empty = threading.Semaphore(BUFFER_SIZE)   # свободные места (сначала 3)
full = threading.Semaphore(0)              # занятые места (сначала 0)
mutex = threading.Semaphore(1)             # доступ к буферу по одному
total = 0


def producer():
    for x in NUMBERS:
        time.sleep(random.uniform(0, 0.05))   # «производство» числа
        empty.acquire()                       # wait(empty): ждём свободное место
        mutex.acquire()                       # wait(mutex)
        buffer.append(x)
        print(f"Производитель положил {x:>3}   буфер {buffer}")
        mutex.release()                       # signal(mutex)
        full.release()                        # signal(full): +1 занятое место


def consumer():
    global total
    for _ in NUMBERS:
        full.acquire()                        # wait(full): ждём, пока есть число
        mutex.acquire()                       # wait(mutex)
        x = buffer.pop(0)
        total += x
        print(f"Потребитель взял      {x:>3}   буфер {buffer}   сумма = {total}")
        mutex.release()                       # signal(mutex)
        empty.release()                       # signal(empty): +1 свободное место
        time.sleep(random.uniform(0, 0.08))   # «обработка» числа


def main():
    print(TITLE)
    print(f"Буфер на {BUFFER_SIZE}: empty = {BUFFER_SIZE}, full = 0, mutex = 1\n")
    p = threading.Thread(target=producer)
    c = threading.Thread(target=consumer)
    p.start(); c.start()
    p.join(); c.join()

    expected = sum(NUMBERS)
    print(f"\nСумма, посчитанная потребителем: {total}")
    print(f"Проверка: {' + '.join(map(str, NUMBERS))} = {expected} —",
          "ВЕРНО" if total == expected else "ОШИБКА")
    print("Буфер ни разу не содержал больше", BUFFER_SIZE, "чисел: производитель ждёт на empty,")
    print("потребитель ждёт на full, а mutex не даёт им менять буфер одновременно.")


if __name__ == "__main__":
    main()
