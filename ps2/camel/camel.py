a = input("camelCase: ")
b = ""
for i in a:
    if i.isupper():
        b += "_"
        b += i.lower()
    else:
        b += i
print("snake_case:", b)
