# Day 30 — Project: Personal Expense Tracker

**Level:** Intermediate project  
**Learning goal:** Build a small expense tracker using functions, lists, dictionaries and file handling.

## 1. Project goal
Create a command-line expense tracker that records a description, category and amount, calculates total spending and saves the entries to a JSON file. JSON is introduced fully on Day 31; this project uses it as a practical preview.

## 2. Requirements
- Add expense entries.
- Reject amounts that are zero or negative.
- Display each expense.
- Calculate total expenses.
- Save records to `expenses.json`.

## 3. Complete starter project
Save as `expense_tracker.py`.

```python
import json
from pathlib import Path

DATA_FILE = Path("expenses.json")


def load_expenses():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if isinstance(data, list):
            return data
        raise ValueError("Expense data must be a list")
    except json.JSONDecodeError:
        print("Saved file is not valid JSON. Starting with an empty list.")
        return []


def save_expenses(expenses):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses, description, category, amount):
    if amount <= 0:
        raise ValueError("Amount must be greater than zero")
    expenses.append({
        "description": description,
        "category": category,
        "amount": amount
    })


def show_summary(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    for expense in expenses:
        print(
            f"{expense['description']} | {expense['category']} | "
            f"{expense['amount']:.2f}"
        )

    total = sum(item["amount"] for item in expenses)
    print(f"Total expenses: {total:.2f}")


expenses = load_expenses()

try:
    description = input("Description: ").strip()
    category = input("Category: ").strip()
    amount = float(input("Amount: "))
    add_expense(expenses, description, category, amount)
    save_expenses(expenses)
    show_summary(expenses)
except ValueError as error:
    print("Could not add expense:", error)
```

## 4. Example entry
```text
Description: Bus fare
Category: Transport
Amount: 120
```
The program saves the record in JSON format and displays the total.

## 5. Project improvements
1. Add a loop and a menu: add, view, summary, exit.
2. Group totals by category.
3. Add a date to each record.
4. Allow a user to delete an expense.
5. Add tests for `add_expense()`.

## 6. Important design note
This is a local learning project. It does not include multiple users, encryption, backups or financial-account integration. Do not store bank passwords or other secrets in the file.

## Daily challenge
Add a category summary that calculates how much was spent on each category. Test with at least five entries across three categories.

---

**Previous:** [Day 29](Day-29-Virtual-Environments-Packages.md)  
**Next:** [Day 31](Day-31-JSON-and-CSV.md)
