import json
import os
from datetime import datetime
import argparse


DATA_FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)

def add_expense(description, amount, category="general"):
    expenses = load_expenses()
    expense = {
        "id": len(expenses) + 1,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "description": description,
        "amount": float(amount),
        "category": category
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Added: {description} — ₹{amount} [{category}]")

def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses yet.")
        return
    print(f"\n{'ID':<5} {'Date':<12} {'Description':<20} {'Category':<12} {'Amount':>8}")
    print("-" * 60)
    for e in expenses:
        print(f"{e['id']:<5} {e['date']:<12} {e['description']:<20} {e['category']:<12} ₹{e['amount']:>7.2f}")

def summary_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses yet.")
        return
    total = sum(e["amount"] for e in expenses)
    print(f"\nTotal spent: ₹{total:.2f}")
    print("\nBy category:")
    categories = {}
    for e in expenses:
        categories[e["category"]] = categories.get(e["category"], 0) + e["amount"]
    for cat, amt in sorted(categories.items(), key=lambda x: -x[1]):
        print(f"  {cat:<15} ₹{amt:.2f}")

def delete_expense(expense_id):
    expenses = load_expenses()
    updated = [e for e in expenses if e["id"] != expense_id]
    if len(updated) == len(expenses):
        print(f"No expense with ID {expense_id}.")
        return
    save_expenses(updated)
    print(f"Deleted expense #{expense_id}")

def main():
    parser = argparse.ArgumentParser(description="CLI Expense Tracker")
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Add an expense")
    add_parser.add_argument("description", type=str)
    add_parser.add_argument("amount", type=float)
    add_parser.add_argument("--category", type=str, default="general")

    subparsers.add_parser("view", help="View all expenses")
    subparsers.add_parser("summary", help="Show spending summary")

    del_parser = subparsers.add_parser("delete", help="Delete an expense by ID")
    del_parser.add_argument("id", type=int)

    args = parser.parse_args()

    if args.command == "add":
        add_expense(args.description, args.amount, args.category)
    elif args.command == "view":
        view_expenses()
    elif args.command == "summary":
        summary_expenses()
    elif args.command == "delete":
        delete_expense(args.id)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()