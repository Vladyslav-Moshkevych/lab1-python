import random
from data import ingredients
from inventory import add_item


def give_ingredients(herbs):
    try:
        count = 0

        for i in range(5):
            name = random.choice(ingredients)

            if add_item(herbs, name, 25, 25):
                count += 1

        print("Отримано інгредієнтів:", count)

        if count < 5:
            print("Частина інгредієнтів не помістилася в інвентар.")
    except (ValueError, TypeError):
        print("Помилка отримання інгредієнтів!")
