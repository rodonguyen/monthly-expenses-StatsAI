import csv
import json
import os


def load_categories():
    """Load category mapping from categories.json"""
    with open("categories.json", "r", encoding="utf-8") as f:
        return json.load(f)


def load_transactions():
    """Load all transactions from expenses.csv"""
    transactions = []
    with open("expenses.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            transactions.append(row)
    return transactions


def save_transactions(transactions):
    """Save transactions back to expenses.csv"""
    with open("expenses.csv", "w", encoding="utf-8", newline="") as f:
        fieldnames = ["Name", "Amount", "Category_num", "Category_name"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(transactions)


def display_categories(categories):
    """Display available categories"""
    print("\nAvailable Categories:")
    print("-" * 50)
    for num, name in sorted(categories.items(), key=lambda x: int(x[0])):
        print(f"  {num:>2}. {name}")
    print("-" * 50)


def main():
    categories = load_categories()
    transactions = load_transactions()

    # Find transactions without category
    uncategorized = [i for i, t in enumerate(transactions) if not t.get("Category_num")]

    if not uncategorized:
        print("All transactions are already categorized!")
        return

    print(f"\nFound {len(uncategorized)} uncategorized transactions.")
    print("Enter category number, 'q' to quit, or 's' to skip current transaction\n")

    display_categories(categories)

    for idx, transaction_idx in enumerate(uncategorized, 1):
        transaction = transactions[transaction_idx]

        print(f"\n[{idx}/{len(uncategorized)}] Transaction:")
        print(f"  Name: {transaction['Name']}")
        print(f"  Amount: ${transaction['Amount']}")
        print(
            f"  Current Category: {transaction.get('Category_num', 'None')} - {transaction.get('Category_name', 'None')}"
        )

        while True:
            user_input = input(
                "\nEnter category number (or 'q' to quit, 's' to skip): "
            ).strip()

            if user_input.lower() == "q":
                print("\nExiting. Progress saved.")
                return

            if user_input.lower() == "s":
                print("Skipped.")
                break

            if user_input in categories:
                category_num = user_input
                category_name = categories[category_num]

                # Update transaction
                transactions[transaction_idx]["Category_num"] = category_num
                transactions[transaction_idx]["Category_name"] = category_name

                # Save immediately
                save_transactions(transactions)

                print(f"✓ Categorized as: {category_num} - {category_name}")
                print("✓ CSV updated!")
                break
            else:
                print(
                    f"Invalid category number. Please enter a number between 1-{len(categories)} or 'q'/'s'."
                )

    print(f"\n✓ Finished categorizing {len(uncategorized)} transactions!")


if __name__ == "__main__":
    main()
