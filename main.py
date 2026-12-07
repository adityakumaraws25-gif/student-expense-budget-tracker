from tracker import ExpenseTracker

def main():
    tracker = ExpenseTracker()
    while True:
        print("\n" + "=" * 42)
        print(" STUDENT EXPENSE & BUDGET TRACKER")
        print("=" * 42)
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View spending summary")
        print("4. Set monthly budget")
        print("5. Check budget status")
        print("6. Export expenses to CSV")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                title = input("Expense title: ").strip()
                category = input("Category (Food/Travel/Study/Other): ").strip().title()
                amount = float(input("Amount (₹): "))
                date = input("Date (YYYY-MM-DD, blank for today): ").strip() or None
                expense = tracker.add_expense(title, category, amount, date)
                print(f"Expense saved: {expense.title} — ₹{expense.amount:.2f}")
            elif choice == "2":
                tracker.display_expenses()
            elif choice == "3":
                tracker.display_summary()
            elif choice == "4":
                budget = float(input("Monthly budget (₹): "))
                tracker.set_monthly_budget(budget)
                print(f"Monthly budget set to ₹{budget:.2f}")
            elif choice == "5":
                tracker.display_budget_status()
            elif choice == "6":
                path = tracker.export_csv()
                print(f"CSV exported to: {path}")
            elif choice == "0":
                print("Thank you for using the tracker. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number from 0 to 6.")
        except (ValueError, TypeError) as error:
            print(f"Input error: {error}")
        except OSError as error:
            print(f"File error: {error}")

if __name__ == "__main__":
    main()
