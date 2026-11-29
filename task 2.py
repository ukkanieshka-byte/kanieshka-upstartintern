import csv
from datetime import datetime
import os
FILENAME = "expenses.csv"
FIELDNAMES = ["Date", "Category", "Amount"]
def setup_file():
  if not os.path.exists(FILENAME):
    with open(FILENAME, mode="w", newline="") as file:
      writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
      writer.writeheader()
def add_expense():
  date_input = input("Enter date (YYYY-MM-DD) [Leave blank for today]: ").strip()
  if not date_input:
    expense_date = datetime.today().strftime("%Y-%m-%d")
  else:
    try:
      valid_date = datetime.strptime(date_input, "%Y-%m-%d")
      expense_date = valid_date.strftime("%Y-%m-%d")
    except ValueError:
      print("Invalid date! Please use YYYY-MM-DD format.")
      return
  category = input("Enter category (e.g., Food, Travel, Bills): ").strip().title()
  if not category:
    print("Category cannot be empty!")
    return
  try:
    amount = float(input("Enter amount: "))
    if amount <= 0:
      print("Invalid amount! Please enter a value greater than 0.")
      return
  except ValueError:
    print("Invalid amount! Please enter a valid number.")
    return
  expense_row = {
      "Date": expense_date,
      "Category": category,
      "Amount": f"{amount:.2f}",
  }
  with open(FILENAME, mode="a", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
    writer.writerow(expense_row)
  print("Expense saved!")
def category_summary():
  totals = {}
  with open(FILENAME, mode="r", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
      category = row["Category"].title()
      amount = float(row["Amount"])
      totals[category] = totals.get(category, 0) + amount
  print("\n--- Category Summary ---")
  if not totals:
    print("No data to summarize.")
    return
  for category, total in totals.items():
    print(f"{category}: {total:.2f}")
  print(f"Grand Total: {sum(totals.values()):.2f}")
def main():
  setup_file()
  while True:
    print("\n=== Personal Expense Tracker ===")
    print("1. Add Expense")
    print("2. Category Summary")
    print("3. Exit")
    choice = input("Choose an option (1-3): ").strip()
    if choice == "1":
      add_expense()
    elif choice == "2":
      category_summary()
    elif choice == "3":
      print("Goodbye!")
      break
    else:
      print("Invalid choice. Please enter 1 to 3.")
if __name__ == "__main__":
  main()
