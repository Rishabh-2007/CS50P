months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

while True:
    date = input("Date: ")
    try:
        month, day, year = date.split("/")
        month = int(month)
        day  = int(day)
        year = int(year)
        if 1 <= month <= 12 and 1 <= day <= 31:
            print(f"{year}-{month:02}-{day:02}")
            break
    except ValueError:
        pass

    try:
        month, day, year = date.split(" ")
        if not day.endswith(","):
            raise ValueError
        index_of_month = months.index(month) + 1
        day = int(day.removesuffix(","))
        year = int(year)
        if 1 <= day <= 31:
            print(f"{year}-{index_of_month:02}-{day:02}")
            break
    except ValueError:
        pass


