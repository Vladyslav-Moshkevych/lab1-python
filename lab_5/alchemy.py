from data import potions, recipes
from inventory import can_add, add_item, remove_item


def brew_potion(herbs, bottles):
    try:
        print("\nДоступні зілля:")

        for i in range(len(potions)):
            print(i + 1, "-", potions[i])

        choice = int(input("Введи номер зілля (0 — назад): "))

        if choice == 0:
            return

        if choice < 1 or choice > len(potions):
            print("Неправильний номер!")
            return

        name = potions[choice - 1]
        recipe = recipes[name]

        for ingredient in recipe:
            if ingredient not in herbs:
                print("Не вистачає інгредієнта:", ingredient)
                return

        if not can_add(bottles, name, 10, 10):
            print("Інвентар зіль заповнений або слот цього зілля повний!")
            return

        for ingredient in recipe:
            remove_item(herbs, ingredient)

        if add_item(bottles, name, 10, 10):
            print("Зілля приготовлено:", name)
        else:
            print("Не вдалося додати зілля до інвентарю.")
    except ValueError:
        print("Потрібно ввести число!")
    except (KeyError, TypeError):
        print("Помилка під час приготування зілля!")
