
import json
import os

FILE_NAME = "account.json"


# Load account details
def load_account():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    return {
        "pin": "1234",
        "balance": 5000,
        "history": []
    }


# Save account details
def save_account(account):
    with open(FILE_NAME, "w") as file:
        json.dump(account, file, indent=4)


# Check balance
def check_balance(account):
    print("\nYour Balance:", account["balance"])


# Deposit money
def deposit(account):
    try:
        amount = float(input("Enter deposit amount: "))

        if amount > 0:
            account["balance"] += amount
            account["history"].append(
                f"Deposited: Rs. {amount}"
            )
            save_account(account)
            print("Money deposited successfully!")

        else:
            print("Enter a valid amount.")

    except ValueError:
        print("Please enter numbers only.")


# Withdraw money
def withdraw(account):
    try:
        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Enter a valid amount.")

        elif amount <= account["balance"]:
            account["balance"] -= amount
            account["history"].append(
                f"Withdrawn: Rs. {amount}"
            )
            save_account(account)
            print("Please collect your cash.")

        else:
            print("Insufficient balance!")

    except ValueError:
        print("Please enter numbers only.")


# Mini statement
def mini_statement(account):
    print("\n--- MINI STATEMENT ---")

    if not account["history"]:
        print("No transactions available.")

    else:
        for transaction in account["history"]:
            print(transaction)


# Change PIN
def change_pin(account):
    old_pin = input("Enter old PIN: ")

    if old_pin == account["pin"]:

        new_pin = input("Enter new 4-digit PIN: ")

        if len(new_pin) == 4 and new_pin.isdigit():
            account["pin"] = new_pin
            save_account(account)
            print("PIN changed successfully!")

        else:
            print("PIN must contain exactly 4 digits.")

    else:
        print("Incorrect old PIN!")


# Main ATM application
account = load_account()

attempts = 0

while attempts < 3:

    pin = input("Enter your ATM PIN: ")

    if pin == account["pin"]:
        print("\nWelcome to Python ATM!")
        break

    else:
        attempts += 1
        print("Incorrect PIN!")

if attempts == 3:
    print("Your account access is blocked.")
else:

    while True:

        print("\n====== ATM MENU ======")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Mini Statement")
        print("5. Change PIN")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance(account)

        elif choice == "2":
            deposit(account)

        elif choice == "3":
            withdraw(account)

        elif choice == "4":
            mini_statement(account)

        elif choice == "5":
            change_pin(account)

        elif choice == "6":
            print("Thank you for using Python ATM!")
            break

        else:
            print("Invalid choice! Please select 1-6.")
