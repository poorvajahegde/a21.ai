from dataclasses import dataclass
from datetime import datetime
import csv
from typing import Dict, List


class InvalidExpenseError(Exception):
    """Raised when an expense has invalid data, such as negative amount."""
    pass


def validate_amount(amount: float) -> None:
    """Validate that amount is non-negative."""
    if amount < 0:
        raise InvalidExpenseError("Expense amount cannot be negative")


def validate_date(date_str: str) -> None:
    """Validate date string format (YYYY-MM-DD)."""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        raise InvalidExpenseError("Date must be in YYYY-MM-DD format")


def validate_category(category: str) -> None:
    """Validate category is not empty."""
    if not category.strip():
        raise InvalidExpenseError("Category cannot be empty")


@dataclass
class Expense:
    """Represents a single expense entry."""
    id: int
    amount: float
    category: str
    date: str
    note: str

    def __post_init__(self):
        validate_amount(self.amount)
        validate_date(self.date)
        validate_category(self.category)


class ExpenseTracker:
    """Manages a collection of expenses with CRUD operations and reports."""
    
    def __init__(self):
        self.expenses: List[Expense] = []
        self.next_id = 1

    def add_expense(self, amount: float, category: str, date: str, note: str = ""):
        """Add a new expense."""
        expense = Expense(self.next_id, amount, category, date, note)
        self.expenses.append(expense)
        self.next_id += 1

    def delete_expense(self, expense_id: int):
        """Delete an expense by ID."""
        self.expenses = [e for e in self.expenses if e.id != expense_id]

    def total_by_category(self) -> Dict[str, float]:
        """Get total expenses by category."""
        totals = {}
        for e in self.expenses:
            totals[e.category] = totals.get(e.category, 0) + e.amount
        return totals

    def monthly_summary(self, year: int, month: int) -> Dict[str, float]:
        """Get monthly expense summary by category."""
        totals = {}
        target = f"{year:04d}-{month:02d}"
        for e in self.expenses:
            if e.date.startswith(target):
                totals[e.category] = totals.get(e.category, 0) + e.amount
        return totals

    def export_csv(self, path: str):
        """Export expenses to CSV file."""
        with open(path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['ID', 'Amount', 'Category', 'Date', 'Note'])
            for e in self.expenses:
                writer.writerow([e.id, e.amount, e.category, e.date, e.note])


def main():
    """Demonstrate ExpenseTracker functionality."""
    tracker = ExpenseTracker()
    
    # Add 5 expenses
    tracker.add_expense(25.50, "Food", "2024-01-15", "Lunch")
    tracker.add_expense(100.00, "Rent", "2024-01-01", "Monthly rent")
    tracker.add_expense(30.00, "Transport", "2024-01-10", "Bus pass")
    tracker.add_expense(45.75, "Food", "2024-01-20", "Groceries")
    tracker.add_expense(200.00, "Utilities", "2024-01-05", "Electricity bill")
    
    # Delete one expense (e.g., ID 3)
    tracker.delete_expense(3)
    
    # Print summaries
    print("Total by Category:", tracker.total_by_category())
    print("January 2024 Summary:", tracker.monthly_summary(2024, 1))


if __name__ == "__main__":
    main()
