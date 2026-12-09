import os
import csv
from datetime import date
import sys 

path = os.path.join("", "data", "expenses.csv")
if not os.path.exists(path):
    print("Error: expenses.csv not found.")
    sys.exit()

else:
    with open("/Users/melaniesutton/Documents/CodeTheDream/python-intro-homework/week-7/data/expenses.csv", 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(row) 

records = []

path = os.path.join("", "data", "expenses.csv")
if not os.path.exists(path):
    print("Error: expenses.csv not found.")
    sys.exit()

else:
    with open(path, "r") as f:
        rows = [r for r in csv.DictReader(f)
        if r["category"] == "Food"]
    print(f"Found {len(rows)} food expenses.")

path = os.path.join("", "data", "expenses.csv")
if not os.path.exists(path):
    print("Error: expenses.csv not found.")
    sys.exit()

else:
    with open("/Users/melaniesutton/Documents/CodeTheDream/python-intro-homework/week-7/data/expenses.csv", 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            records.append(row)

for item in records:
    item['amount'] = float(item['amount'])

food = [item for item in records if item['category'] == 'Food']
print(food)

total = 0 
for item in food:
    total = total + item['amount']
print("Total:", total)

# Generate today's date
today = date.today().strftime("%B %d, %Y")
#write in the file
with open("food_report.txt", "w") as report:
    report.write(f"Food Expense Report — generated {today}\n")

    for item in food:
        report.write(
            f'{item["date"]}: ${item["amount"]:.2f}\n'
        )

    report.write(f"Total: ${total:.2f}\n")

from datetime import datetime
now = datetime.now()
