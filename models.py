from dataclasses import dataclass
from math import ceil
from database import connect

@dataclass
class Seller:
    name: str
    rating: float
    balance: int
    id: int|None = None

@dataclass
class Product:
    name: str
    price: int
    quantity: int
    seller_id: int
    id: int|None = None

    def show(self):
        """Выводит инфо о продукте в консоль"""
        print(self)
    
    def discount(self, percent):
        """Уменьшает цену на указанный процент скидки от 1 до 99"""
        if 0 < percent < 100:
            self.price = max(1, round(self.price*(1-percent/100)))
            
    @classmethod
    def get_by_id(cls, product_id: int) -> Product:
        connection = connect()
        # получить строку из бд
        cursor = connection.execute("""
            select * from products
            where id = ?
        """, (product_id,))
        result = cursor.fetchone()
        print(dict(result))
        if result:
            return cls(**dict(result))
        else:
            return None

if __name__ == "__main__":
    # p = Product("RTX 5070", 65000, 5, 1)
    # print(p)
    # p.discount(10)
    # print(p)
    p2 = Product.get_by_id(4)