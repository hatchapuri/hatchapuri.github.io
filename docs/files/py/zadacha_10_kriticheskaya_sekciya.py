TITLE = "Задача 10. Критическая секция"
TOPIC = "Синхронизация"
THREADS = True
CONDITION = """Два потока работают с общей банковской суммой в 100 000 тенге.
Первый поток снимает 15 000 тенге, второй добавляет 20 000 тенге.
Требуется реализовать безопасное изменение баланса с использованием
механизма взаимного исключения."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
START_BALANCE = 100_000
WITHDRAW = 15_000
DEPOSIT = 20_000
# ==========================================

import threading
import time

balance = START_BALANCE
lock = threading.Lock()


# ---------- БЕЗ защиты ----------
def withdraw_unsafe():
    global balance
    current = balance            # прочитали
    time.sleep(0.05)             # «обработка операции» — второй поток успевает прочитать
    balance = current - WITHDRAW # записали


def deposit_unsafe():
    global balance
    current = balance
    time.sleep(0.05)
    balance = current + DEPOSIT


# ---------- С защитой (Lock) ----------
def withdraw_safe():
    global balance
    with lock:                   # вход в критическую секцию
        current = balance
        time.sleep(0.05)
        if current >= WITHDRAW:  # проверка и списание — внутри одной секции
            balance = current - WITHDRAW
            print(f"   [поток 1] снято {WITHDRAW:,}, баланс {balance:,}".replace(",", " "))
        else:
            print("   [поток 1] недостаточно средств")
                                 # выход из критической секции


def deposit_safe():
    global balance
    with lock:
        current = balance
        time.sleep(0.05)
        balance = current + DEPOSIT
        print(f"   [поток 2] внесено {DEPOSIT:,}, баланс {balance:,}".replace(",", " "))


def run(f1, f2):
    global balance
    balance = START_BALANCE
    t1, t2 = threading.Thread(target=f1), threading.Thread(target=f2)
    t1.start(); t2.start()
    t1.join(); t2.join()
    return balance


def money(x):
    return f"{x:,}".replace(",", " ") + " тенге"


def main():
    print(TITLE)
    expected = START_BALANCE - WITHDRAW + DEPOSIT
    print(f"Ожидаемый баланс: {money(START_BALANCE)} - {money(WITHDRAW)} + {money(DEPOSIT)} = {money(expected)}\n")

    print("1) Без взаимного исключения:")
    result = run(withdraw_unsafe, deposit_unsafe)
    print(f"   итоговый баланс: {money(result)}", "— ОШИБКА!" if result != expected else "")
    print("   Оба потока прочитали 100 000, и последняя запись затёрла первую")
    print("   (потерянное обновление). Получается 85 000 или 120 000.")

    print("\n2) С Lock (критическая секция):")
    result = run(withdraw_safe, deposit_safe)
    print(f"   итоговый баланс: {money(result)}", "— ВЕРНО" if result == expected else "— ОШИБКА")
    print("\nКритическая секция — участок кода, где поток работает с общими данными.")
    print("Lock гарантирует, что в ней одновременно находится только один поток,")
    print("поэтому операции снятия и пополнения выполняются строго по очереди.")


if __name__ == "__main__":
    main()
