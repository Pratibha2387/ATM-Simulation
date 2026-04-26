balance = 1000
statement = []


def show_balance():
    print("\nCurrent Balance:", balance)


def deposit():
    global balance

    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance += amount
        statement.append(f"Deposited: {amount}")
        print("Money deposited successfully")
    else:
        print("Invalid amount")


def withdraw():
    global balance

    amount = float(input("Enter withdraw amount: "))

    if amount > balance:
        print("Insufficient balance")
    elif amount <= 0:
        print("Invalid amount")
    else:
        balance -= amount
        statement.append(f"Withdrawn: {amount}")
        print("Money withdrawn successfully")


def show_statement():
    print("\n--- TRANSACTION STATEMENT ---")

    if len(statement) == 0:
        print("No transactions yet")
    else:
        for item in statement:
            print(item)