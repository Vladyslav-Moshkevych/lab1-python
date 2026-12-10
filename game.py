from inventory import show_inventory
from days import give_ingredients
from alchemy import brew_potion
from economy import sell_potions


def start_game():
    day = 1
    gold = 0
    herbs = {}
    bottles = {}

    print("Вітаємо у грі АЛХІМІК!")
    print("Твоя мета — заробити 1000 золотих за 15 днів.")

    give_ingredients(herbs)

    while day <= 15:
        print("\nДЕНЬ:", day)
        print("Золото:", gold)
        print("\n1 — Показати інгредієнти")
        print("2 — Показати зілля")
        print("3 — Приготувати зілля")
        print("4 — Завершити день і продати зілля")
        print("0 — Вийти з гри")

        try:
            choice = int(input("Твій вибір: "))

            if choice == 1:
                show_inventory(herbs)
            elif choice == 2:
                show_inventory(bottles)
            elif choice == 3:
                brew_potion(herbs, bottles)
            elif choice == 4:
                gold = sell_potions(bottles, gold)

                if gold >= 1000:
                    print("\nВітаємо! Ти переміг і став відомим алхіміком!")
                    return

                day += 1

                if day <= 15:
                    give_ingredients(herbs)
            elif choice == 0:
                print("Ти вийшов з гри.")
                return
            else:
                print("Неправильний вибір!")
        except ValueError:
            print("Введи число від 0 до 4!")
        except Exception as error:
            print("Сталася помилка:", error)

    print("\n15 днів минуло.")
    if gold >= 1000:
        print("Ти переміг!")
    else:
        print("На жаль, ти не заробив 1000 золотих. Гру завершено.")
    print("Твоє золото:", gold)
