# Инвентарь героя

inventory = [
    {"name": "Меч", "weight": 5},
    {"name": "Зелье", "weight": 1},
    {"name": "Зелье", "weight": 1},
    {"name": "Щит", "weight": 7},
]
gold = 0
m = 50


def show_inventory():
    if not inventory:
        print("Рюкзак пуст.")
        return
    for item in inventory:
        print(f"- {item['name']} ({item['weight']} кг)")


def total_weight():
    """Считает, сколько весит весь рюкзак."""
    total = 0
    for item in inventory:
        total += item["weight"]
    return total


def add_item():
    name = input("Название предмета: ").strip()
    weight = int(input("Вес: "))
    if total_weight() > m:
        print("Рюкзак слишком тяжёлый!")
        return
    inventory.append({"name": name, "weight": weight})
    print(f"{name} теперь в рюкзаке.")


def drop_item():
    name = input("Что выбросить? ").strip()
    for item in inventory:
        if item["name"].lower() == name.lower():
            inventory.remove(item)
            print(f"{item['name']} выброшен.")
            return
    print("Такого предмета нет.")


def drop_all():
    name = input("Какие предметы выбросить? ").strip()
    for item in inventory:
        if item["name"] == name:
            inventory.remove(item)
    print(f"Все предметы «{name}» выброшены.")


def sell_item():
    name = input("Что продать? ").strip()
    print("DEBUG:", inventory)
    for item in inventory:
        if item["name"].lower() == name.lower():
            price = item["weight"] * 3
            inventory.remove(item)
            gold += price
            print(f"{item['name']} продан за {price} золотых.")
            return
    print("Такого предмета нет.")


def clear_inventory():
    inventory = []
    print("Рюкзак очищен.")


def save_inventory():
    f = open("inventory.txt", "w")
    for item in inventory:
        f.write(item["name"] + "\n")
    print("Инвентарь сохранён.")


while True:
    command = input(
        "\nКоманда (список, взять, выбросить, выбросить всё, продать, вес, очистить, сохранить, выход): "
    ).strip().lower()

    if command == "список":
        show_inventory()
    elif command == "взять":
        add_item()
    elif command == "выбросить":
        drop_item()
    elif command == "выбросить всё":
        drop_all()
    elif command == "продать":
        sell_item()
    elif command == "вес":
        print(f"Вес рюкзака: {total_weight()} из {m} кг. Золото: {gold}")
    elif command == "очистить":
        clear_inventory()
    elif command == "сохранить":
        save_inventory()
    elif command == "выход":
        print("Удачного похода!")
        break
    else:
        print("Не знаю такой команды.")
