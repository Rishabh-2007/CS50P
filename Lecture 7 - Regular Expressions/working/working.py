import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    isCorrect = re.search(r"^(([0-9][0-2]*):*([0-5][0-9])*) ([A-P]M) to (([0-9][0-2]*):*([0-5][0-9])*) ([A-P]M)$", s)
    if isCorrect:
        parts = isCorrect.groups()
        if int(parts[1]) > 12 or int(parts[5]) > 12:
            raise ValueError
        return f"{new_format(parts[1], parts[2], parts[3])} to {new_format(parts[5], parts[6], parts[7])}"
    else:
        raise ValueError

def new_format( hour, min, am_pm):
    hour = int(hour)
    if am_pm == "AM" and hour == 12:
        hour = 0
    elif am_pm == "PM" and hour != 12:
        hour += 12
    if min is None:
        min = "00"
    return f"{hour:02}:{min}"


if __name__ == "__main__":
    main()
