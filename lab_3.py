
products = [
    ["Хліб", 25.50, 10],
    ["Молоко", 42.00, 8],
    ["Сік", 35.00, 7],
    ["Шоколад", 55.90, 5]
]

cart = []

while True:
    print("\n1. Каталог")
    print("2. Додати товар")
    print("3. Видалити товар")
    print("4. Кошик")
    print("5. Купити")
    print("6. Адміністратор")
    print("0. Вихід")

    choice = input("Ваш вибір: ")

    if choice == "1":
        for i in range(len(products)):
            print(i + 1, products[i][0], products[i][1], "грн")

    elif choice == "2":
        for i in range(len(products)):
            print(i + 1, products[i][0], products[i][1], "грн")

        number = int(input("Номер товару: "))

        if 1 <= number <= len(products):
            p = products[number - 1]

            if p[2] > 0:
                cart.append(p)
                p[2] -= 1
                print("Товар додано")
            else:
                print("Товару немає")

    elif choice == "3":
        if len(cart) > 0:
            for i in range(len(cart)):
                print(i + 1, cart[i][0])

            number = int(input("Номер товару: "))

            if 1 <= number <= len(cart):
                p = cart.pop(number - 1)
                p[2] += 1
                print("Товар видалено")
        else:
            print("Кошик порожній")

    elif choice == "4":
        total = 0

        for p in cart:
            print(p[0], p[1], "грн")
            total += p[1]

        print("Разом:", f"{total:.2f}", "грн")

    elif choice == "5":
        if len(cart) > 0:
            total = sum(p[1] for p in cart)
            print("До сплати:", f"{total:.2f}", "грн")
            cart.clear()
            print("Покупку завершено")
        else:
            print("Кошик порожній")

    elif choice == "6":
        password = input("Пароль: ")

        if password == "1234":
            for p in products:
                print(p[0], "Залишок:", p[2])
        else:
            print("Неправильний пароль")

    elif choice == "0":
        break

    else:
        print("Неправильний вибір")
