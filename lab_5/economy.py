from data import prices


def sell_potions(bottles, gold):
    try:
        earned = 0

        for name in bottles:
            earned += prices[name] * bottles[name]

        if earned == 0:
            print("Немає зіль для продажу.")
            return gold

        gold += earned
        bottles.clear()

        print("Зілля продано!")
        print("Отримано золота:", earned)
        print("Усього золота:", gold)

        return gold
    except (KeyError, TypeError):
        print("Помилка під час продажу!")
        return gold
