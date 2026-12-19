TITLE = "Задача 13. Взаимная блокировка (Deadlock)"
TOPIC = "Тупики"
THREADS = True
CONDITION = """Два процесса используют два ресурса R1 и R2.
Процесс P1 захватывает R1 и ожидает R2. Процесс P2 захватывает R2 и ожидает R1.
Требуется: построить граф распределения ресурсов; объяснить возникновение
deadlock; предложить два способа предотвращения; реализовать один из способов."""

import threading
import time

GRAPH = r"""
Граф распределения ресурсов (R -> P: ресурс выделен, P -> R: процесс ждёт ресурс):

          выделен               ждёт
    R1 -------------> P1 -------------> R2
    ^                                    |
    |  ждёт                     выделен  |
    |                                    v
    +--------------- P2 <----------------+

В графе есть цикл R1 -> P1 -> R2 -> P2 -> R1 — это и есть deadlock.
"""

TIMEOUT = 1.0   # сколько секунд ждём ресурс, чтобы заметить зависание


def with_deadlock():
    r1, r2 = threading.Lock(), threading.Lock()
    both_holding = threading.Barrier(2)    # чтобы оба точно успели взять первый ресурс
    result = {}

    def worker(name, first, second, n1, n2):
        with first:
            print(f"   {name} захватил {n1}")
            both_holding.wait()
            print(f"   {name} ждёт {n2}...")
            got = second.acquire(timeout=TIMEOUT)   # без таймаута ждали бы вечно
            if got:
                second.release()
            result[name] = got

    t1 = threading.Thread(target=worker, args=("P1", r1, r2, "R1", "R2"))
    t2 = threading.Thread(target=worker, args=("P2", r2, r1, "R2", "R1"))
    t1.start(); t2.start(); t1.join(); t2.join()
    return result


def with_ordering():
    """Способ 1: оба процесса берут ресурсы в одном порядке — сначала R1, потом R2.
    Цикл ожидания возникнуть не может."""
    r1, r2 = threading.Lock(), threading.Lock()
    done = []

    def worker(name):
        with r1:
            print(f"   {name} захватил R1")
            time.sleep(0.1)
            with r2:
                print(f"   {name} захватил R2 — работает с обоими ресурсами")
                time.sleep(0.1)
        print(f"   {name} освободил R1 и R2")
        done.append(name)

    threads = [threading.Thread(target=worker, args=(n,)) for n in ("P1", "P2")]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return done


def main():
    print(TITLE)
    print(GRAPH)

    print("1) Демонстрация взаимной блокировки:")
    result = with_deadlock()
    for name, got in sorted(result.items()):
        print(f"   {name}: {'получил ресурс' if got else f'не дождался за {TIMEOUT} с — заблокирован'}")
    if not any(result.values()):
        print("   Оба процесса держат свой ресурс и ждут чужой — DEADLOCK.")

    print("\nПочему возникает: выполняются все 4 условия Коффмана:")
    print("  1. Взаимное исключение — ресурс может держать только один процесс.")
    print("  2. Удержание и ожидание — процесс держит R1 и при этом ждёт R2.")
    print("  3. Нет принудительного освобождения — отобрать ресурс нельзя.")
    print("  4. Циклическое ожидание — P1 ждёт P2, а P2 ждёт P1.")

    print("\nСпособы предотвращения (нарушить хотя бы одно условие):")
    print("  Способ 1. Единый порядок захвата: все процессы берут R1, потом R2.")
    print("            Нарушает циклическое ожидание.")
    print("  Способ 2. Захват всех ресурсов сразу (или освобождение своих, если")
    print("            второй ресурс занят, и повтор). Нарушает удержание и ожидание.")

    print("\n2) Реализация способа 1 (единый порядок R1 -> R2):")
    done = with_ordering()
    print(f"   Завершились: {', '.join(done)} — deadlock не возник.")


if __name__ == "__main__":
    main()
