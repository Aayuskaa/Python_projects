from database import connect_db


def monthly_summary():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT type, SUM(amount)
    FROM expenses
    GROUP BY type
    """)

    result = cursor.fetchall()

    conn.close()

    print("\n------ Monthly Summary ------")

    for row in result:
        print(f"{row[0]} : Rs {row[1]}")


def category_report():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT category, SUM(amount)
    FROM expenses
    GROUP BY category
    """)

    result = cursor.fetchall()

    conn.close()

    print("\n------ Category Report ------")

    for row in result:
        print(f"{row[0]} : Rs {row[1]}")