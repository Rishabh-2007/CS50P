a = input("Expression: ")

x, y, z = a.split(" ")

if y == "+":
    print(round(float(x) + float(z), 1))
elif y == "-":
    print(round(float(x) - float(z), 1))
elif y == "*":
    print(round(float(x) * float(z), 1))
elif y == "/":
    print(round(float(x) / float(z), 1))

