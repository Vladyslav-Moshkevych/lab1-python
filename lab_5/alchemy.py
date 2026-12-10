from data import potions, prices
from inventory import remove_item, add_item

def brew_potion(herbs, bottles):
    try:
        print("Вибери зілля:")

        for i in range(len(potions)):
            print(i + 1, "-", potions[i])

        choice = int(input("Твій вибір: "))

        if choice >= 1 and choice <= len(potions):
            name = potions[choice - 1]

            if len(bottles) < 10:
                add_item(bottles, name, 10, 10)
                print("Зілля приготовлено!")
            else:
                print("Інвентар зіль повний!")

        else:
            print("Неправильний номер!")

    except:
        print("Помилка приготування зілля!")
