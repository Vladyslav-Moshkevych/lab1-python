def can_add(inventory, name, max_slots, max_stack):
    try:
        if name in inventory:
            return inventory[name] < max_stack
        return len(inventory) < max_slots
    except (TypeError, KeyError):
        print("Помилка перевірки інвентарю!")
        return False


def add_item(inventory, name, max_slots, max_stack):
    try:
        if name in inventory:
            if inventory[name] < max_stack:
                inventory[name] += 1
                return True
            print("У цьому слоті вже максимальна кількість предметів!")
            return False

        if len(inventory) < max_slots:
            inventory[name] = 1
            return True

        print("Інвентар повний!")
        return False
    except (TypeError, KeyError):
        print("Помилка додавання предмета!")
        return False


def remove_item(inventory, name):
    try:
        if name not in inventory:
            print("Такого предмета немає!")
            return False

        inventory[name] -= 1

        if inventory[name] <= 0:
            del inventory[name]

        return True
    except (TypeError, KeyError):
        print("Помилка видалення предмета!")
        return False


def show_inventory(inventory):
    try:
        if len(inventory) == 0:
            print("Інвентар порожній!")
            return

        for name in inventory:
            print(name, "-", inventory[name])
    except (TypeError, KeyError):
        print("Помилка показу інвентарю!")
