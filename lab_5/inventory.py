
def add_item(inventory, name, max_slots, max_stack):
    try:
        if name in inventory:
            if inventory[name] < max_stack:
                inventory[name] += 1
                print("Предмет додано!")
            else:
                print("У цьому слоті вже 25 предметів!")
        else:
            if len(inventory) < max_slots:
                inventory[name] = 1
                print("Предмет додано!")
            else:
                print("Інвентар повний!")

    except:
        print("Сталася помилка!")


def remove_item(inventory, name):
    try:
        if name in inventory:
            inventory[name] -= 1

            if inventory[name] == 0:
                del inventory[name]

            print("Предмет видалено!")
        else:
            print("Такого предмета немає!")

    except:
        print("Помилка видалення!")


def show_inventory(inventory):
    try:
        print("Інвентар:")

        for name in inventory:
            print(name, "-", inventory[name])

        if len(inventory) == 0:
            print("Інвентар порожній!")

    except:
        print("Помилка!")
