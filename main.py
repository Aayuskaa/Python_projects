from database import create_table 
from charts import show_category_pie_chart
from expense import (
    add_expense,
    view_expenses,
    delete_expense
)
from reports import (
    monthly_summary,
    category_report
)
from utils import get_date


def menu():
    print("\n====== Expense Tracker ======")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. Delete Transaction")
    print("4. Monthly Summary")
    print("5. Category Report")
    print("6. Category Pie Chart")
    print("7. Exit")


def main():
    create_table()

    while True:
        menu()

        choice = input("Enter choice: ")

        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            description = input("Enter description: ")

            transaction_type = input(
                "Type (income/expense): "
            ).lower()

            date = get_date()

            add_expense(
                amount,
                category,
                description,
                date,
                transaction_type
            )

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            expense_id = int(
                input("Enter ID to delete: ")
            )
            delete_expense(expense_id)

        elif choice == "4":
            monthly_summary()

        elif choice == "5":
            category_report()

        elif choice == "6":
            show_category_pie_chart()

        elif choice == "7":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()