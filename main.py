
cart = {}
while True:
    print("\n1 - Добавить товар")
    print("2 - Удалить товар")
    print("3 - Показать товар")
    print("4 - Выйти")
    choice = input("Выберите действие")
    if choice == "1":
        name = input("Введите название товара:")
        price = input("Введите цену товара:")
        cart[name] = price
        print("Товар добавлен!")
    elif choice == "2":
        name = input("Какой товар удалить?:")
        if name in cart:
            del cart[name]
            print("Товар удален!")
        else:
            print("Такого товара нет!")
    elif choice == "3":
        if len(cart) == 0:
            print("Корзина пуста!")
        else:
            print("В корзине:")
            for name in cart:
                print(name, "-", cart[name], "руб.")
    elif choice == "4":
        print("Покеда")
        break
    else:
        print("Введите номер от 1-4:")