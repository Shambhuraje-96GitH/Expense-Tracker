import pandas as pd

from db import connect


def add_expense(expense):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO expenses (title, amount, category, date) VALUES (?, ?, ?, ?)",
        expense.to_tuple(),
    )

    conn.commit()
    conn.close()


def view_expenses():
    conn = connect()
    query = "SELECT id, title, amount, category, date FROM expenses ORDER BY date DESC, id DESC"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df
