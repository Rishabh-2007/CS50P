from datetime import date
import inflect
import sys

p = inflect.engine()

class Calculator:
    def __init__(self,dob):
        self.dob = dob
        self.todaysDate = date.today()

    @staticmethod
    def get_dob():
        dob = input("Enter your DOB (YYYY:MM:DD): ")
        try:
            dob = date.fromisoformat(dob)
            return Calculator(dob)
        except ValueError:
            sys.exit("Invalid Date Format. Enter YYYY-MM-DD format.")

    def convert_to_words(self):
        days_lived = (self.todaysDate - self.dob).days
        minutes_lived = days_lived*24*60
        min_to_words = p.number_to_words(minutes_lived, andword="")
        min_to_words = min_to_words.capitalize()
        return min_to_words


def main():
    mydob = Calculator.get_dob()
    result = mydob.convert_to_words()
    print(f"{result} minutes")

...


if __name__ == "__main__":
    main()
