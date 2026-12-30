expenses = []
try:
    with open("expenses.txt") as f:
        for line in f:
            name, amount = line.strip().split(",")
            expenses.append((name, float(amount)))
except:
    pass
while True:
    print("1. Add expense")
    print("2. View expenses")
    print("3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Expense name: ")
        amount = float(input("Amount: "))
        expenses.append((name, amount))
        with open("expenses.txt", "a") as file:
            file.write(f"{name},{amount}\n")
        print("Added")
    elif choice == "2":
        for name, amount in expenses:
            print(name, "-", amount)
        total = sum(amount for name, amount in expenses)
        print("Total:", total)
    elif choice == "3":
        break
