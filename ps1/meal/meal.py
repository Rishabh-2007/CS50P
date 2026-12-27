def main():
    a = input("What time is it? ")
    time = convert(a)
    if 7 <= time <= 8:
        print("breakfast time")
    elif 12 <= time <= 13:
        print("lunch time")
    elif 18 <= time <= 19:
        print("dinner time")
    else:
        exit()



def convert(time):
    hours, minutes = map(int, time.split(":"))
    total_minutes = hours * 60 + minutes
    return total_minutes / 60


if __name__ == "__main__":
    main()
