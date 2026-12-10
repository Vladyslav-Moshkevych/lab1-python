import random
from data import ingredients
from inventory import add_item

def give_ingredients(herbs):
    try:
        count = 0

        for i in range(5):
            name = random.choice(ingredients)
            add_item(herbs, name, 25, 25)
            count += 1

        print("Отримано інгредієнтів:", count)

    except:
        print("Помилка отримання інгредієнтів!")
