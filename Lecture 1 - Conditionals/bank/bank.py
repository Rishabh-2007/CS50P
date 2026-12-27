a = input("Greetings: ").strip().lower()

if a[0:5] == "hello":
    print("$0")
elif a[0] == "h" and a != "hello":
    print("$20")
else:
    print("$100")

