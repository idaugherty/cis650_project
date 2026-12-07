import sqlite3
import sys
from contextlib import closing
from pathlib import Path

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from config import DB_PATH, SCHEMA_PATH


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    with open(SCHEMA_PATH, encoding="utf-8") as file:
        schema = file.read()
    with closing(get_connection()) as connection:
        connection.executescript(schema)


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully.")
