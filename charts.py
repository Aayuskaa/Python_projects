import sqlite3
import matplotlib.pyplot as plt

DB_NAME = "finance.db"


def get_data():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT category, SUM(amount)
    FROM expenses
    GROUP BY category
    """)

    data = cursor.fetchall()
    conn.close()

    return data


def show_category_pie_chart():
    data = get_data()

    if not data:
        print("No data to show")
        return

    categories = [row[0] for row in data]
    amounts = [row[1] for row in data]

    plt.pie(amounts, labels=categories, autopct="%1.1f%%")
    plt.title("Expense by Category")
    plt.show()