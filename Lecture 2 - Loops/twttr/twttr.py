a = input("Input: ")
b = ""
for i in a:
    if i.lower() not in "aeiou":
        b += i
print(f"Output: {b}")
