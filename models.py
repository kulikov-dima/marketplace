from dataclasses import dataclass
from math import ceil
from database import connect


@dataclass
class Seller:
    name: str
    rating: float
    balance: int
    id: int | None = None

    @classmethod
    def get_by_id(cls, seller_id: int) -> Seller:
        connection = connect()
        cursor = connection.execute(
            """
            select * from sellers
            where id = ?
        """,
            (seller_id,),
        )
        result = cursor.fetchone()
        print(dict(result))
        if result:
            return cls(**dict(result))
        else:
            return None

    @classmethod
    def all(cls):
        con = connect()

        cursor = con.execute("""
            SELECT *
            FROM sellers
        """)

        rows = cursor.fetchall()

        con.close()

        sellers = []

        for row in rows:
            seller = cls(**row)
            sellers.append(seller)

        return sellers
    
    def save(self):
        """добавляет или обновляет данные в таблице в БД"""
        connection = connect()
        try:
            if self.id is None:
                cursor = connection.execute(
                    """
                    INSERT INTO sellers (name, rating, balance)
                    VALUES
                    (?,?,?)
                """, (self.name, self.rating, self.balance))
                self.id = cursor.lastrowid
            else:
                cursor = connection.execute("""
                    UPDATE sellers 
                    SET name = ?,
                    rating = ?,
                    balance = ?
                    WHERE id = ?
                """, (self.name, self.rating, self.balance, self.id))
            connection.commit()
        finally:
            connection.close()
        return self.id

    def delete(self):
        """удаляет строку из базы данных"""
        connection = connect()
        try:
            cursor = connection.execute("""
                DELETE FROM sellers
                where id = ?
            """,(self.id,))
            connection.commit()
        finally:
            connection.close()
        return cursor.lastrowid

    def show(self) -> None:
        print(f"Продавец: {self.name} | Рейтинг: {self.rating} | Баланс: {self.balance}")

@dataclass
class Product:
    name: str
    price: int
    quantity: int
    seller_id: int
    id: int | None = None

    def show(self):
        """Выводит инфо о продукте в консоль"""
        print(self)

    def discount(self, percent):
        """Уменьшает цену на указанный процент скидки от 1 до 99"""
        if 0 < percent < 100:
            self.price = max(1, round(self.price * (1 - percent / 100)))

    @classmethod
    def get_by_id(cls, product_id: int) -> Product:
        connection = connect()
        # получить строку из бд
        cursor = connection.execute(
            """
            select * from products
            where id = ?
        """,
            (product_id,),
        )
        result = cursor.fetchone()
        print(dict(result))
        if result:
            return cls(**dict(result))
        else:
            return None

    @classmethod
    def all(cls) -> list[Product]:
        con = connect()

        cursor = con.execute("""
            SELECT *
            FROM products
        """)

        rows = cursor.fetchall()

        con.close()

        products = []
        for row in rows:
            product = cls(**row)
            products.append(product)
        return products

    def save(self):
        """добавляет или обновляет данные в таблице в БД"""
        connection = connect()
        try:
            if self.id is None:
                cursor = connection.execute(
                    """
                    INSERT INTO products (name, price, quantity, seller_id)
                    VALUES
                    (?,?,?,?)
                """, (self.name, self.price, self.quantity, self.seller_id))
                self.id = cursor.lastrowid
            else:
                cursor = connection.execute("""
                    UPDATE products 
                    SET name = ?,
                    price = ?,
                    quantity = ?,
                    seller_id = ?
                    WHERE id = ?
                """, (self.name, self.price, self.quantity, self.seller_id, self.id))
            connection.commit()
        finally:
            connection.close()
        return self.id

    def delete(self):
        """удаляет строку из базы данных"""
        connection = connect()
        try:
            cursor = connection.execute("""
                DELETE FROM products
                where id = ?
            """,(self.id,))
            connection.commit()
        finally:
            connection.close()
        return cursor.lastrowid
    def show(self) -> None:
        print(f"Название: {self.name} | Цена: {self.price} | Продавец: {self.seller_id}")


if __name__ == "__main__":
    p = Product.get_by_id(1)
    print(p)
    p.save()  # insert
    p.price = 5000
    p.save()  # update
    
    # Реализовать для класса Seller методы get_by_id(), all() и save().
    # Добавить в класс Product метод get_by_seller(seller_id)

    