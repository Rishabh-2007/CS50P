import json
import random
import string
from pathlib import Path
from validator_collection import validators, checkers, errors

def generate_account_number(existing=()):
    while True:
        chars = (
            random.choices(string.ascii_letters, k=4)
            + random.choices(string.digits, k=4)
            + random.choices("!@#$%^&*", k=1)
        )
        random.shuffle(chars)
        account_no = "".join(chars)
        if account_no not in existing:
            return account_no

def is_valid_pin(pin):
    pin = str(pin)
    return len(pin) == 4 and pin.isascii() and pin.isdigit()

def validate_account(info):
    if info["age"] < 18:
        return "Sorry, you must be at least 18 to create an account."
    if not is_valid_pin(info["pin"]):
        return "PIN must be exactly 4 digits."
    if not checkers.is_email(info["email"]):
        return "Not a valid email address."
    if info["name"].strip() == "":
        return "Name cannot be empty."
    return ""

def find_user(data, account_no, pin):
    for user in data:
        if str(user["accountNo"]) == str(account_no) and str(user["pin"]) == str(pin):
            return user
    return None

def parse_amount(text):
    try:
        amount = int(text)
    except ValueError:
        return None
    return amount if amount > 0 else None



class Bank:
    database = "data.json"
    data = []

    try:
        if Path(database).exists():
            with open(database) as file:
                data = json.load(file)
    except Exception as e:
        print(f"An exception occurred as {e}.")

    @classmethod
    def __update(cls):
        with open(cls.database, "w") as file:
            json.dump(cls.data, file, indent=4)

    def __login(self):
        account_no = input("Enter your account number: ").strip()
        pin = input("Enter your pin: ").strip()
        user = find_user(Bank.data, account_no, pin)
        if user is None:
            print("No data found.")
        return user

    def Createaccount(self):
        name = input("Enter your name: ").strip()
        try:
            age = int(input("Enter your age: "))
        except ValueError:
            print("Age must be a number.")
            return
        email = input("Enter your email: ").strip()
        pin = input("Create your 4 digit pin: ").strip()

        info = {"name": name, "age": age, "email": email, "pin": pin}
        error = validate_account(info)
        if error:
            print(error)
            return

        info["accountNo"] = generate_account_number(
            {str(user["accountNo"]) for user in Bank.data}
        )
        info["balance"] = 0

        print("\nAccount has been created successfully.\n")
        for key in info:
            print(f"{key} : {info[key]}")
        print("\nPlease note down your account number.\n")
        Bank.data.append(info)
        Bank.__update()

    def depositmoney(self):
        user = self.__login()
        if user is None:
            return

        amount = parse_amount(input("Enter amount to be deposited: "))
        if amount is None or amount > 10000:
            print("Only amount above 0 and up to 10000 can be deposited.")
        else:
            user["balance"] += amount
            Bank.__update()
            print("\nAmount Credited Successfully.\n")

    def withdrawmoney(self):
        user = self.__login()
        if user is None:
            return

        amount = parse_amount(input("Enter amount to be withdrawn: "))
        if amount is None:
            print("Enter a valid amount above 0.")
        elif user["balance"] < amount:
            print("\nInsufficient Balance.\n")
        else:
            user["balance"] -= amount
            Bank.__update()
            print("\nAmount Debited Successfully.\n")

    def showdetails(self):
        user = self.__login()
        if user is None:
            return

        print("\n----------------Details----------------")
        for key in user:
            print(f"{key} : {user[key]}")

    def updatedetails(self):
        user = self.__login()
        if user is None:
            return

        print("\n**********# Age, AccountNumber, Balance Can't be Change. #**********")
        print("----------If you want to skip press \"Enter\"----------\n")

        name = input("Enter your new name: ").strip()
        email = input("Enter your new email: ").strip()
        pin = input("Enter your new pin: ").strip()

        if email != "" and not checkers.is_email(email):
            print("Not a valid email address. Nothing was updated.")
            return
        if pin != "" and not is_valid_pin(pin):
            print("PIN must be exactly 4 digits. Nothing was updated.")
            return

        if name != "":
            user["name"] = name
        if email != "":
            user["email"] = email
        if pin != "":
            user["pin"] = pin

        Bank.__update()
        print("\nDetails Updated Successfully.")

    def delete(self):
        user = self.__login()
        if user is None:
            return

        check = input("Are you sure to delete your account? Enter y to delete, anything else to cancel: ")
        if check.strip().lower() == "y":
            Bank.data.remove(user)
            Bank.__update()
            print("\nAccount DELETED Successfully.\n")
        else:
            print("Account was not deleted.")

def main():
    user = Bank()
    print("press 1 for creating an account")
    print("press 2 for depositing moneny in account")
    print("press 3 for withdrawing from account")
    print("press 4 for details")
    print("press 5 for updating your details")
    print("press 6 for deleting your account")

    try:
        check = int(input("Tell me your response: "))
    except ValueError:
        print("Please enter a number from 1 to 6.")
        return
    actions = {
            1: user.Createaccount,
            2: user.depositmoney,
            3: user.withdrawmoney,
            4: user.showdetails,
            5: user.updatedetails,
            6: user.delete,
        }
    action = actions.get(check)
    if action is None:
        print("Please enter a number from 1 to 6.")
    else:
        action()

if __name__ == "__main__":
    main()

