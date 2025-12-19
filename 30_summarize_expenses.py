import csv
import json
import math
from collections import defaultdict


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


def summarize_expenses():
    """Summarize expenses by category"""
    categories = load_categories()
    transactions = load_transactions()

    # Initialize category totals
    category_totals = defaultdict(float)
    category_counts = defaultdict(int)

    # Process transactions
    uncategorized_total = 0.0
    uncategorized_count = 0

    for transaction in transactions:
        amount = float(transaction.get("Amount", 0))
        category_name = transaction.get("Category_name", "").strip()
        category_num = transaction.get("Category_num", "").strip()

        if category_num and category_num in categories:
            # Use category number to get the correct category name from categories.json
            correct_category_name = categories[category_num]
            # Count as expense (use absolute value)
            category_totals[correct_category_name] += abs(amount)
            category_counts[correct_category_name] += 1
        else:
            uncategorized_total += abs(amount)
            uncategorized_count += 1

    # Get all category names in order
    category_names = [categories[str(i)] for i in sorted(categories.keys(), key=int)]

    # Create summary row with categories as columns
    # Round all values up to the nearest dollar
    summary_row = {}
    for cat_name in category_names:
        total = category_totals.get(cat_name, 0.0)
        summary_row[cat_name] = int(math.ceil(total))

    # Add uncategorized if any
    if uncategorized_total > 0:
        summary_row["Uncategorized"] = int(math.ceil(uncategorized_total))

    # Display summary
    print("\n" + "=" * 80)
    print("EXPENSE SUMMARY BY CATEGORY (Categories as Columns)")
    print("=" * 80)

    # Print column headers
    print("\nCategory Columns:")
    print("-" * 80)
    header_line = " | ".join([f"{cat:<20}" for cat in category_names])
    print(header_line)
    print("-" * 80)

    # Print values
    value_line = " | ".join(
        [f"${summary_row.get(cat, 0):>19}" for cat in category_names]
    )
    print(value_line)

    if uncategorized_total > 0:
        print(f"\nUncategorized: ${summary_row.get('Uncategorized', 0)}")

    print("=" * 80)

    # Write to CSV file with categories as columns
    print("\nWriting monthly_summary.csv...")
    with open("monthly_summary.csv", "w", encoding="utf-8", newline="") as f:
        # Create header row with all categories
        header = category_names.copy()
        if uncategorized_total > 0:
            header.append("Uncategorized")

        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        writer.writerow(summary_row)

    print("monthly_summary.csv created successfully!")


if __name__ == "__main__":
    summarize_expenses()
