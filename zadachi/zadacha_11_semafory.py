TITLE = "Задача 11. Семафоры"
TOPIC = "Синхронизация"
THREADS = True
CONDITION = """В системе имеется 3 одинаковых принтера и 7 процессов, которым необходимо
печатать документы.
Требуется: создать семафор со значением 3; организовать доступ процессов
к принтерам; исключить одновременное использование одного принтера
несколькими процессами; проверить работу системы."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
PRINTERS = 3
PROCESSES = 7
# ==========================================

import random
import threading
import time

printers_sem = threading.Semaphore(PRINTERS)   # счётчик свободных принтеров
pool_lock = threading.Lock()                    # защищает список свободных принтеров
print_lock = threading.Lock()                   # чтобы строки вывода не перемешивались
free_printers = list(range(1, PRINTERS + 1))
owner = {}          # принтер -> процесс, который на нём печатает
active = 0          # сколько процессов печатает прямо сейчас
max_active = 0
errors = []


def log(msg):
    with print_lock:
        print(msg)


def process(pid):
    global active, max_active
    log(f"Процесс {pid}: хочет печатать (ждёт свободный принтер)")
    with printers_sem:                     # wait(S): если S = 0 — ждём
        with pool_lock:
            printer = free_printers.pop(0)   # берём конкретный свободный принтер
            if printer in owner:
                errors.append(f"принтер {printer} уже занят процессом {owner[printer]}")
            owner[printer] = pid
            active += 1
            max_active = max(max_active, active)
            now = active
        log(f"Процесс {pid}: ПЕЧАТАЕТ на принтере {printer} (занято принтеров: {now})")
        time.sleep(random.uniform(0.2, 0.5))   # печать документа
        with pool_lock:
            del owner[printer]
            free_printers.append(printer)
            active -= 1
        log(f"Процесс {pid}: закончил, освободил принтер {printer}")
                                           # signal(S) — выход из with


def main():
    print(TITLE)
    print(f"Семафор S = {PRINTERS}: столько процессов могут печатать одновременно.\n")
    threads = [threading.Thread(target=process, args=(i,)) for i in range(1, PROCESSES + 1)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print("\nПроверка:")
    print(f"  максимум одновременно печатало: {max_active} (не больше {PRINTERS}) —",
          "ВЕРНО" if max_active <= PRINTERS else "ОШИБКА")
    print("  один принтер у двух процессов сразу:", "не было — ВЕРНО" if not errors else errors)
    print(f"  все {PROCESSES} процессов напечатали, принтеры свободны: {sorted(free_printers)}")
    print("\nСемафор ограничивает число процессов у принтеров (не больше трёх),")
    print("а список свободных принтеров под Lock гарантирует, что каждый процесс")
    print("получает свой отдельный принтер.")


if __name__ == "__main__":
    main()
