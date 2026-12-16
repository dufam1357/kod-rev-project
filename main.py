# Инвентарь героя

inventory = [
    {"name": "Меч", "weight": 5},
    {"name": "Зелье", "weight": 1},
    {"name": "Щит", "weight": 7},
]


def show_inventory():
    if not inventory:
        print("Рюкзак пуст.")
        return
    for item in inventory:
        print(f"- {item['name']} ({item['weight']} кг)")


def add_item():
    name = input("Название предмета: ").strip()
    weight = input("Вес: ").strip()
    if not weight.isdigit():
        print("Вес должен быть целым числом.")
        return
    inventory.append({"name": name, "weight": int(weight)})
    print(f"{name} теперь в рюкзаке.")


def drop_item():
    name = input("Что выбросить? ").strip()
    for item in inventory:
        if item["name"].lower() == name.lower():
            inventory.remove(item)
            print(f"{item['name']} выброшен.")
            return
    print("Такого предмета нет.")


while True:
    command = input("\nКоманда (список, взять, выбросить, выход): ").strip().lower()

    if command == "список":
        show_inventory()
    elif command == "взять":
        add_item()
    elif command == "выбросить":
        drop_item()
    elif command == "выход":
        print("Удачного похода!")
        break
    else:
        print("Не знаю такой команды.")
