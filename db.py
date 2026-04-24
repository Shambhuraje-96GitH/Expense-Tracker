import sqlite3


DB_NAME = "data.db"


def connect():
    return sqlite3.connect(DB_NAME, check_same_thread=False)


def create_table():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
        """
    )

    conn.commit()
    conn.close()
