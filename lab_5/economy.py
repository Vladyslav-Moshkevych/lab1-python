from data import prices

def sell_potions(bottles, gold):
    try:
        earned = 0

        for name in bottles:
            earned += prices[name] * bottles[name]

        gold += earned
        bottles.clear()

        print("Зілля продано!")
        print("Отримано золота:", earned)
        print("Всього золота:", gold)

        return gold

    except:
        print("Помилка під час продажу!")
        return gold
