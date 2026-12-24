from models import Product, Seller

if __name__ == "__main__":
    while True:
        print("1. Все товары")
        print("2. Все продавцы")
        print("3. Поиск товаров")
        print("4. Добавить товар")
        print("5. Изменить цену товара")
        print("6. Удалить товар")
        print("7. Товары по ИД продавца")
        print("0. Выход")
        c = input("Введите номер: ")
        if c == "0":
            break
        elif c == "1":
            sellers = Seller.all()
            for s in sellers:
                s.show()
        elif c == "2":
            products = Product.all()
            for p in products:
                p.show()
        elif c == "3":
            ...
        elif c == "4":
            l = [
                input("")
            ]
        elif c == "5":
            ...
        elif c == "6":
            ...
        elif c == "7":
            ...
