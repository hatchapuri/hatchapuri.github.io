"""Меню: выбор и запуск любой из 30 задач.
Запуск: python menu.py        — меню
        python menu.py 5      — сразу задача 5
"""
import importlib
import sys

MODULES = [
    "zadacha_01_fcfs", "zadacha_02_sjf", "zadacha_03_round_robin", "zadacha_04_priority",
    "zadacha_05_sravnenie", "zadacha_06_pereklyuchenie_konteksta", "zadacha_07_sostoyaniya_processa",
    "zadacha_08_vzaimodeystvie_processov", "zadacha_09_gonka_dannyh", "zadacha_10_kriticheskaya_sekciya",
    "zadacha_11_semafory", "zadacha_12_producer_consumer", "zadacha_13_deadlock",
    "zadacha_14_obnaruzhenie_tupikov", "zadacha_15_algoritm_bankira", "zadacha_16_potoki_proizvoditelnost",
    "zadacha_17_stranicy", "zadacha_18_preobrazovanie_adresa", "zadacha_19_fifo", "zadacha_20_lru",
    "zadacha_21_fifo_vs_lru", "zadacha_22_fragmentaciya", "zadacha_23_virtualnaya_pamyat",
    "zadacha_24_tlb", "zadacha_25_faylovoe_prostranstvo", "zadacha_26_indeksnoe_raspredelenie",
    "zadacha_27_katalogi", "zadacha_28_disk_fcfs", "zadacha_29_disk_sstf", "zadacha_30_raid",
]


def run_task(n):
    module = importlib.import_module(MODULES[n - 1])
    print("=" * 72)
    print("УСЛОВИЕ:")
    print(module.CONDITION)
    print("=" * 72)
    print()
    module.main()
    print()


def main():
    if len(sys.argv) > 1:
        run_task(int(sys.argv[1]))
        return
    titles = [importlib.import_module(m).TITLE for m in MODULES]
    while True:
        print("\n" + "=" * 72)
        print("  ОПЕРАЦИОННЫЕ СИСТЕМЫ — 30 практических задач с решениями")
        print("=" * 72)
        for i in range(0, len(titles), 2):
            left = titles[i].replace("Задача ", "")
            right = titles[i + 1].replace("Задача ", "") if i + 1 < len(titles) else ""
            print(f"  {left[:34]:<36}{right[:34]}")
        print("-" * 72)
        choice = input("Номер задачи (1-30), 0 — выход: ").strip()
        if choice == "":
            continue
        if choice in ("0", "q", "exit", "выход"):
            break
        if not choice.isdigit() or not 1 <= int(choice) <= len(MODULES):
            print("Нужно ввести число от 1 до 30.")
            continue
        print()
        try:
            run_task(int(choice))
        except Exception as e:  # чтобы меню не закрывалось при ошибке
            print("Ошибка при выполнении:", e)
        input("Нажмите Enter, чтобы вернуться в меню...")


if __name__ == "__main__":
    main()
