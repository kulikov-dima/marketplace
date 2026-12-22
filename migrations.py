from database import connect


def create_tables():
    connection = connect()
    connection.execute("DROP TABLE IF EXISTS sellers")
    connection.execute("DROP TABLE IF EXISTS products")
    connection.execute("""
        CREATE TABLE sellers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            rating REAL check(rating BETWEEN 0 AND 5),
            balance INTEGER DEFAULT 0 check(balance >= 0) 
        )
    """)
    connection.execute("""
        CREATE TABLE products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            price INTEGER check(price > 0),
            quantity INTEGER check(quantity >= 0),
            seller_id INTEGER NOT NULL REFERENCES sellers(id)
        )
    """)
    connection.close()


def insert_test_data():
    sellers = [
        (1, "TechZone", 4.8, 0),
        (2, "GameStore", 4.6, 0),
        (3, "AppleWorld", 4.9, 0),
        (4, "ChinaShop", 3.2, 0),
        (5, "MegaMarket", 4.1, 0),
    ]
    products = [
        (1, "RTX 5070", 65000, 5, 1),
        (2, "Ryzen 7 7800X3D", 35000, 12, 1),
        (3, "PlayStation 5", 55000, 7, 2),
        (4, "Xbox Series X", 52000, 3, 2),
        (5, "iPhone 16", 85000, 15, 3),
        (6, "MacBook Air", 105000, 4, 3),
        (7, "AirPods Pro", 22000, 10, 3),
        (8, "Игровая мышь", 500, 150, 4),
        (9, "Механическая клавиатура", 2500, 32, 4),
        (10, "Steam Deck", 60000, 0, 2),
        (11, 'Монитор 27"', 18000, 8, 1),
        (12, "USB-кабель", 150, 500, 4),
    ]
    connection = connect()
    connection.executemany("""
        INSERT INTO sellers
        values (?,?,?,?)
    """, sellers)
    connection.executemany("""
        INSERT INTO products
        values (?,?,?,?,?)
    """, products)
    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_tables()
    insert_test_data()
