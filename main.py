import json
import os

# Constants for configuration
DATA_FILE = "expenses.json"
CURRENCY_SYMBOL = "₹"


def load_expenses():
    """Load expenses from JSON file if it exists, otherwise return an empty list."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("Warning: Could not decode expenses file. Starting with an empty list.")
            return []
    return []


def save_expenses(expenses):
    """Save expenses list to JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)
    print("Expenses saved successfully!")


def add_expense(expenses):
    """Prompt user for details and add a new expense."""
    print("\n--- Add New Expense ---")
    
    # Read amount with validation
    while True:
        try:
            amount_input = input(f"Enter amount ({CURRENCY_SYMBOL}): ").strip()
            amount = float(amount_input)
            if amount <= 0:
                print("Amount must be greater than 0. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a valid number (e.g., 12.50).")

    # Read category and description
    category = input("Enter category (e.g., Food, Books, Transport, Entertainment): ").strip()
    if not category:
        category = "Uncategorized"

    description = input("Enter description: ").strip()
    if not description:
        description = "No description"

    # Create expense dictionary
    expense = {
        "amount": amount,
        "category": category,
        "description": description
    }

    # Add to list
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Added expense: {CURRENCY_SYMBOL}{amount:.2f} [{category}] - {description}")


def view_expenses(expenses):
    """Display all recorded expenses formatted as a table."""
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'#':<4} | {'Category':<15} | {'Amount':<10} | {'Description'}")
    print("-" * 55)

    for index, item in enumerate(expenses, start=1):
        category = item.get("category", "General")
        amount = item.get("amount", 0.0)
        description = item.get("description", "")
        print(f"{index:<4} | {category:<15} | {CURRENCY_SYMBOL}{amount:<9.2f} | {description}")


def calculate_total(expenses):
    """Calculate and display total sum of all expenses."""
    print("\n--- Total Expenses ---")
    if not expenses:
        print(f"Total expenses: {CURRENCY_SYMBOL}0.00")
        return

    total = sum(item["amount"] for item in expenses)
    print(f"Total spent across {len(expenses)} item(s): {CURRENCY_SYMBOL}{total:.2f}")


def search_by_category(expenses):
    """Search and display expenses matching a given category."""
    print("\n--- Search Expenses by Category ---")
    if not expenses:
        print("No expenses available to search.")
        return

    query = input("Enter category to search for: ").strip().lower()
    matches = [item for item in expenses if item["category"].lower() == query]

    if not matches:
        print(f"No expenses found under category '{query}'.")
        return

    print(f"\nFound {len(matches)} item(s) in category '{query.capitalize()}':")
    print(f"{'#':<4} | {'Category':<15} | {'Amount':<10} | {'Description'}")
    print("-" * 55)

    category_total = 0.0
    for index, item in enumerate(matches, start=1):
        print(f"{index:<4} | {item['category']:<15} | {CURRENCY_SYMBOL}{item['amount']:<9.2f} | {item['description']}")
        category_total += item["amount"]

    print("-" * 55)
    print(f"Category Total: {CURRENCY_SYMBOL}{category_total:.2f}")


def delete_expense(expenses):
    """Delete an expense by its index number in the list."""
    print("\n--- Delete an Expense ---")
    if not expenses:
        print("No expenses available to delete.")
        return

    view_expenses(expenses)
    
    while True:
        choice = input("\nEnter the '#' number of the expense to delete (or 'c' to cancel): ").strip()
        if choice.lower() == 'c':
            print("Deletion canceled.")
            return
        
        try:
            index = int(choice) - 1
            if 0 <= index < len(expenses):
                removed = expenses.pop(index)
                save_expenses(expenses)
                print(f"Deleted: {CURRENCY_SYMBOL}{removed['amount']:.2f} [{removed['category']}] - {removed['description']}")
                return
            else:
                print(f"Invalid number. Please enter a number between 1 and {len(expenses)}.")
        except ValueError:
            print("Invalid input. Please enter a valid number or 'c' to cancel.")


def main():
    """Main program execution loop."""
    print("========================================")
    print("   Welcome to Student Expense Tracker   ")
    print("========================================")

    # Load existing expenses from file
    expenses = load_expenses()
    if expenses:
        print(f"Loaded {len(expenses)} existing expense(s) from memory.")

    while True:
        print("\nMAIN MENU:")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Calculate Total Expenses")
        print("4. Search Expenses by Category")
        print("5. Delete an Expense")
        print("6. Exit")

        choice = input("Select an option (1-6): ").strip()

        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            calculate_total(expenses)
        elif choice == '4':
            search_by_category(expenses)
        elif choice == '5':
            delete_expense(expenses)
        elif choice == '6':
            print("\nThank you for using Student Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice! Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
