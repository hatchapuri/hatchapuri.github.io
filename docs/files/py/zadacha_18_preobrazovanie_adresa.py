TITLE = "Задача 18. Преобразование виртуального адреса"
TOPIC = "Память"
CONDITION = """Размер страницы равен 1024 байтам. Виртуальный адрес составляет 4500.
Таблица страниц: страница 0 -> кадр 5, 1 -> 2, 2 -> 8, 3 -> 1, 4 -> 6.
Требуется преобразовать виртуальный адрес в физический и показать вычисления."""

# ===== ИСХОДНЫЕ ДАННЫЕ (можно менять) =====
PAGE_SIZE = 1024
VIRTUAL_ADDRESS = 4500
PAGE_TABLE = {0: 5, 1: 2, 2: 8, 3: 1, 4: 6}   # виртуальная страница -> физический кадр
# ==========================================


def main():
    print(TITLE, "\n")
    page, offset = divmod(VIRTUAL_ADDRESS, PAGE_SIZE)
    print("1) Делим виртуальный адрес на номер страницы и смещение:")
    print(f"   страница = {VIRTUAL_ADDRESS} div {PAGE_SIZE} = {page}")
    print(f"   смещение = {VIRTUAL_ADDRESS} mod {PAGE_SIZE} = {VIRTUAL_ADDRESS} - {page * PAGE_SIZE} = {offset}")

    if page not in PAGE_TABLE:
        print(f"\nСтраницы {page} нет в таблице — страничное прерывание (Page Fault).")
        return
    frame = PAGE_TABLE[page]
    print(f"\n2) По таблице страниц: страница {page} -> кадр {frame}")

    physical = frame * PAGE_SIZE + offset
    print("\n3) Физический адрес = кадр x размер страницы + смещение")
    print(f"   = {frame} x {PAGE_SIZE} + {offset} = {frame * PAGE_SIZE} + {offset} = {physical}")
    print(f"\nОтвет: виртуальный адрес {VIRTUAL_ADDRESS} -> физический адрес {physical}")
    print("Смещение при преобразовании не меняется, меняется только номер страницы на номер кадра.")


if __name__ == "__main__":
    main()
