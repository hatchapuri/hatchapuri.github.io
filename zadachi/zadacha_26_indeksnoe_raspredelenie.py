TITLE = "Задача 26. Индексное распределение файлов"
TOPIC = "Файловые системы"
CONDITION = """Файл занимает 12 блоков по 4 КБ. Для хранения адресов используется индексный
блок размером 4 КБ, каждый адрес занимает 4 байта.
Требуется определить размер индексного блока, максимальное количество
адресов и общую занимаемую память с учётом индексного блока."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
FILE_BLOCKS = 12
BLOCK_KB = 4
INDEX_BLOCK_KB = 4
ADDRESS_BYTES = 4
# ==========================================


def main():
    print(TITLE, "\n")
    print("При индексном распределении у файла есть отдельный индексный блок,")
    print("в котором записаны адреса всех его блоков данных.\n")

    index_bytes = INDEX_BLOCK_KB * 1024
    print(f"1) Размер индексного блока: {INDEX_BLOCK_KB} КБ = {index_bytes} байт")

    max_addr = index_bytes // ADDRESS_BYTES
    print(f"\n2) Максимум адресов в индексном блоке: {index_bytes} / {ADDRESS_BYTES} = {max_addr}")
    print(f"   Значит, максимальный размер файла с одним индексным блоком:")
    print(f"   {max_addr} x {BLOCK_KB} КБ = {max_addr * BLOCK_KB} КБ = {max_addr * BLOCK_KB // 1024} МБ")

    used = FILE_BLOCKS * ADDRESS_BYTES
    print(f"\n   Наш файл использует {FILE_BLOCKS} адресов = {used} байт индексного блока,")
    print(f"   остальные {index_bytes - used} байт не используются.")

    data_kb = FILE_BLOCKS * BLOCK_KB
    total_kb = data_kb + INDEX_BLOCK_KB
    print(f"\n3) Общая занимаемая память:")
    print(f"   данные: {FILE_BLOCKS} x {BLOCK_KB} КБ = {data_kb} КБ")
    print(f"   + индексный блок {INDEX_BLOCK_KB} КБ")
    print(f"   = {total_kb} КБ ({FILE_BLOCKS + 1} блоков)")
    print(f"\nНакладные расходы на индекс: {INDEX_BLOCK_KB} / {total_kb} = {INDEX_BLOCK_KB / total_kb * 100:.1f}% места.")
    print("Для маленьких файлов это заметно; для больших используют многоуровневые")
    print("индексы (как inode в ext4: прямые, косвенные, двойные косвенные блоки).")


if __name__ == "__main__":
    main()
