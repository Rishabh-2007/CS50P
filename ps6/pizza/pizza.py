from tabulate import tabulate
import sys
import csv

table = []

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
else:
    csvFile = sys.argv[1]
    if csvFile.endswith(".csv"):
        try:
            with open(csvFile) as file:
                read = csv.reader(file)
                for row in read:
                    table.append(row)
                print(tabulate(table, tablefmt = "grid", headers = "firstrow"))
        except FileNotFoundError:
            sys.exit("File does not exist")
    else:
        sys.exit("Not a csv File")
