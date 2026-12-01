import sqlite3
from config import DB_PATH, SCHEMA_PATH

def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def init_db():
    connection = get_connection()
    cursor = connection.cursor()
    with open(SCHEMA_PATH, "r") as file:
        cursor.executescript(file.read())
    connection.commit()
    connection.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully.")