import json
from datetime import datetime


class ExpenseManager:
def __init__(self):
self.file = "data.json"
try:
with open(self.file, "r") as f:
self.data = json.load(f)
except:
self.data = {"income": [], "expenses": []}


def save(self):
with open(self.file, "w") as f:
json.dump(self.data, f, indent=4)


def add_income(self, amount):
self.data["income"].append({
"amount": amount,
"date": str(datetime.now())
})
self.save()
print("✅ Income added")


def add_expense(self, amount, category):
self.data["expenses"].append({
"amount": amount,
"category": category,
"date": str(datetime.now())
})
self.save()
print("✅ Expense added")


def show_balance(self):
income = sum(i["amount"] for i in self.data["income"])
expense = sum(e["amount"] for e in self.data["expenses"])
print(f"💼 Balance: ₹{income - expense}")


def monthly_summary(self):
summary = {}
for e in self.data["expenses"]:
summary[e["category"]] = summary.get(e["category"], 0) + e["amount"]


print("\n📊 Monthly Summary")
for cat, amt in summary.items():
print(f"{cat}: ₹{amt}")
