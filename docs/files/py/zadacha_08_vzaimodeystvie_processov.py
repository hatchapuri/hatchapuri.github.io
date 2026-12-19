TITLE = "Задача 8. Взаимодействие процессов"
TOPIC = "Синхронизация"
CONDITION = """Два процесса должны обмениваться данными через общий буфер размером 5 элементов.
Требуется разработать модель Producer–Consumer, определить поведение при
заполнении буфера и при его опустошении, а также описать алгоритм синхронизации."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
BUFFER_SIZE = 5
# Кто пытается действовать на каждом шаге: P — производитель, C — потребитель.
# Сначала производитель быстрее (буфер переполнится), потом потребитель (опустеет).
SCENARIO = "PPPPPP" + "CCCCCCC" + "P"
# ==========================================


class Model:
    def __init__(self):
        self.buffer = []
        self.empty = BUFFER_SIZE   # семафор: свободные места
        self.full = 0              # семафор: занятые места
        self.producer_sleeps = False
        self.consumer_sleeps = False
        self.next_item = 1

    def state(self):
        return f"buffer={self.buffer} empty={self.empty} full={self.full}"

    # --- производитель ---
    def producer(self):
        if self.producer_sleeps:
            print("  Производитель спит (ждёт свободного места)")
            return
        if self.empty == 0:                        # wait(empty) блокирует
            self.producer_sleeps = True
            print("  Производитель: wait(empty) -> empty = 0, БУФЕР ПОЛОН, производитель засыпает")
            return
        self.empty -= 1                            # wait(empty)
        self.put()

    def put(self):
        item = self.next_item
        self.next_item += 1
        self.buffer.append(item)                   # wait(mutex) ... signal(mutex)
        print(f"  Производитель положил {item}")
        if self.consumer_sleeps:                   # signal(full) будит потребителя
            self.consumer_sleeps = False
            print("  signal(full) будит потребителя")
            self.take()
        else:
            self.full += 1                         # signal(full)

    # --- потребитель ---
    def consumer(self):
        if self.consumer_sleeps:
            print("  Потребитель спит (ждёт данных)")
            return
        if self.full == 0:                         # wait(full) блокирует
            self.consumer_sleeps = True
            print("  Потребитель: wait(full) -> full = 0, БУФЕР ПУСТ, потребитель засыпает")
            return
        self.full -= 1                             # wait(full)
        self.take()

    def take(self):
        item = self.buffer.pop(0)                  # wait(mutex) ... signal(mutex)
        print(f"  Потребитель взял {item}")
        if self.producer_sleeps:                   # signal(empty) будит производителя
            self.producer_sleeps = False
            print("  signal(empty) будит производителя")
            self.put()
        else:
            self.empty += 1                        # signal(empty)


def main():
    print(TITLE)
    print(f"Буфер на {BUFFER_SIZE} элементов. Семафоры: empty = {BUFFER_SIZE} (свободные места),")
    print("full = 0 (занятые места), mutex = 1 (с буфером работает только один процесс).\n")

    m = Model()
    for step, who in enumerate(SCENARIO, 1):
        print(f"Шаг {step}: ход {'производителя' if who == 'P' else 'потребителя'}")
        m.producer() if who == "P" else m.consumer()
        print(f"  -> {m.state()}\n")

    print("Поведение:")
    print("  * Буфер заполнен (empty = 0): производитель засыпает на wait(empty),")
    print("    пока потребитель не заберёт элемент и не выполнит signal(empty).")
    print("  * Буфер пуст (full = 0): потребитель засыпает на wait(full),")
    print("    пока производитель не положит элемент и не выполнит signal(full).")
    print("  * Всегда выполняется: empty + full = размер буфера (когда никто не внутри).")
    print("\nАлгоритм синхронизации (псевдокод):")
    print("  Производитель:            Потребитель:")
    print("    while true:               while true:")
    print("      x = произвести()          wait(full)")
    print("      wait(empty)               wait(mutex)")
    print("      wait(mutex)               x = буфер.взять()")
    print("      буфер.положить(x)         signal(mutex)")
    print("      signal(mutex)             signal(empty)")
    print("      signal(full)              потребить(x)")
    print("\nПорядок важен: если сначала взять mutex, а потом ждать empty/full, процесс")
    print("уснёт, держа mutex, второй процесс не войдёт в буфер — получится deadlock.")


if __name__ == "__main__":
    main()
