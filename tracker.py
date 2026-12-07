"""Core logic for the Student Expense & Budget Tracker."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, asdict
from datetime import date, datetime
from pathlib import Path
import csv
import json

DATA_DIR = Path("data")
EXPENSE_FILE = DATA_DIR / "expenses.json"
BUDGET_FILE = DATA_DIR / "budget.json"
EXPORT_FILE = DATA_DIR / "expenses_export.csv"

@dataclass
class Expense:
    title: str
    category: str
    amount: float
    date: str

    def __post_init__(self):
        self.title = self.title.strip()
        self.category = self.category.strip().title()
        if not self.title:
            raise ValueError("Expense title cannot be empty.")
        if self.amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        try:
            datetime.strptime(self.date, "%Y-%m-%d")
        except ValueError as exc:
            raise ValueError("Date must use YYYY-MM-DD format.") from exc

class Report(ABC):
    """Abstraction: report classes must implement generate()."""
    @abstractmethod
    def generate(self, expenses):
        pass

class SummaryReport(Report):
    """Inheritance and polymorphism: concrete report implementation."""
    def generate(self, expenses):
        total = sum(item.amount for item in expenses)
        by_category = {}
        for item in expenses:
            by_category[item.category] = by_category.get(item.category, 0) + item.amount
        return {"total": total, "count": len(expenses), "by_category": by_category}

class ExpenseTracker:
    def __init__(self):
        self.__expenses = []
        self.__monthly_budget = 0.0
        DATA_DIR.mkdir(exist_ok=True)
        self._load_expenses()
        self._load_budget()

    @property
    def expenses(self):
        """Encapsulation: expose a copy rather than the internal list."""
        return list(self.__expenses)

    @property
    def monthly_budget(self):
        return self.__monthly_budget

    def add_expense(self, title, category, amount, expense_date=None):
        if expense_date is None:
            expense_date = date.today().isoformat()
        expense = Expense(title, category, float(amount), expense_date)
        self.__expenses.append(expense)
        self._save_expenses()
        return expense

    def _save_expenses(self):
        with EXPENSE_FILE.open("w", encoding="utf-8") as file:
            json.dump([asdict(item) for item in self.__expenses], file, indent=2)

    def _load_expenses(self):
        if EXPENSE_FILE.exists():
            try:
                with EXPENSE_FILE.open("r", encoding="utf-8") as file:
                    rows = json.load(file)
                self.__expenses = [Expense(**row) for row in rows]
            except (json.JSONDecodeError, TypeError, KeyError, ValueError):
                print("Warning: expense data could not be loaded; starting with an empty list.")
                self.__expenses = []

    def set_monthly_budget(self, amount):
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Budget must be greater than zero.")
        self.__monthly_budget = amount
        with BUDGET_FILE.open("w", encoding="utf-8") as file:
            json.dump({"monthly_budget": amount}, file, indent=2)

    def _load_budget(self):
        if BUDGET_FILE.exists():
            try:
                with BUDGET_FILE.open("r", encoding="utf-8") as file:
                    self.__monthly_budget = float(json.load(file).get("monthly_budget", 0))
            except (json.JSONDecodeError, TypeError, ValueError):
                self.__monthly_budget = 0.0

    def display_expenses(self):
        if not self.__expenses:
            print("No expenses recorded yet.")
            return
        print("\nDATE       | CATEGORY | TITLE                 | AMOUNT")
        print("-" * 62)
        for item in sorted(self.__expenses, key=lambda entry: entry.date, reverse=True):
            print(f"{item.date} | {item.category:<8} | {item.title[:21]:<21} | ₹{item.amount:,.2f}")

    def display_summary(self):
        report = SummaryReport().generate(self.__expenses)
        print("\n--- Spending Summary ---")
        print(f"Number of expenses: {report['count']}")
        print(f"Total spending: ₹{report['total']:,.2f}")
        if not report["by_category"]:
            print("No category data available.")
        else:
            print("Spending by category:")
            for category, amount in sorted(report["by_category"].items()):
                print(f"  {category}: ₹{amount:,.2f}")

    def display_budget_status(self):
        if self.__monthly_budget <= 0:
            print("No monthly budget set. Choose option 4 first.")
            return
        month = date.today().strftime("%Y-%m")
        spent = sum(e.amount for e in self.__expenses if e.date.startswith(month))
        remaining = self.__monthly_budget - spent
        print(f"Budget for {month}: ₹{self.__monthly_budget:,.2f}")
        print(f"Spent this month: ₹{spent:,.2f}")
        print(f"Remaining: ₹{remaining:,.2f}")
        if remaining < 0:
            print("Alert: monthly budget exceeded.")
        else:
            print("You are within your monthly budget.")

    def export_csv(self):
        with EXPORT_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["title", "category", "amount", "date"])
            writer.writeheader()
            for item in self.__expenses:
                writer.writerow(asdict(item))
        return EXPORT_FILE
