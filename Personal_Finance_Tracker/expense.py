from database import connect_db


def add_expense(amount, category, description, date, transaction_type):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO expenses
    (amount, category, description, date, type)
    VALUES (?, ?, ?, ?, ?)
    """, (amount, category, description, date, transaction_type))

    conn.commit()
    conn.close()

    print("Transaction added successfully!")


def view_expenses():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    data = cursor.fetchall()

    conn.close()

    if not data:
        print("No transactions found.")
        return

    print("\n------ Transactions ------")

    for row in data:
        print(row)


def delete_expense(expense_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id=?",
        (expense_id,)
    )

    conn.commit()
    conn.close()

    print("Transaction deleted successfully!")