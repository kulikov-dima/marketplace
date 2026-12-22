import sqlite3
def connect() -> sqlite3.Connection:
    connection = sqlite3.connect("marketplace.db")
    connection.execute("PRAGMA FOREIGN_KEYS = on")
    connection.row_factory = sqlite3.Row
    return connection
