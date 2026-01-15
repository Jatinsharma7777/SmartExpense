from expense_manager import ExpenseManager


def menu():
print("\n💰 SmartExpense Tracker")
print("1. Add Income")
print("2. Add Expense")
print("3. View Balance")
print("4. Monthly Summary")
print("5. Exit")


manager = ExpenseManager()


while True:
menu()
choice = input("Choose an option: ")


if choice == "1":
amount = float(input("Enter income amount: "))
manager.add_income(amount)


elif choice == "2":
amount = float(input("Enter expense amount: "))
category = input("Enter category: ")
manager.add_expense(amount, category)


elif choice == "3":
manager.show_balance()


elif choice == "4":
manager.monthly_summary()


elif choice == "5":
print("👋 Exiting SmartExpense")
break


else:
print("❌ Invalid choice")
