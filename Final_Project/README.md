# Bank Management System

#### Video Demo: [https://youtu.be/WZawj3w6fng]

#### Description:

The bank management system was something I put together for the final project in CS50's Introduction to Programming with Python. It is basically a command line program that lets people handle simple account stuff through a menu.

You can:

- Make a new account with your name, age, email and a four digit PIN
- Deposit or take out money
- View what is in the account
- Change some details later
- Delete the account

All the info ends up in a JSON file so it stays around after you close the program.

# Files

- project.py holds the main function and the Bank class, along with helpers like making account numbers or checking if a PIN is valid.
- test_project.py runs some pytest tests on those helpers.
- requirements.txt has the libraries needed.
- data.json gets made on its own once you save the first account.

# How to run

Install the requirements, then run the program:

---
pip install -r requirements.txt
python project.py
---

The tests are run separately with pytest:

---
pytest test_project.py
---

## Design choices

- I went with JSON instead of anything fancier, since setting up a database felt like overkill for this.
- I kept the validation bits outside the class so they could be checked on their own.
- PINs are stored as text, so ones starting with zero still work.
- Account numbers are generated randomly and checked against existing ones.
- There are checks for bad emails, wrong PINs and negative amounts to stop crashes.
- The program asks before deleting anything.

# Limitations

- PINs sit in data.json as plain text, which is not great for anything real. They should be hashed, but I did not get that far.
- Some parts of the menu flow feel a bit rushed when you actually use it.

