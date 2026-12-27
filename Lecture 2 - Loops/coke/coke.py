a = 50

print(f"Amount due: {a}")

while(a > 0):
    b = int(input("Insert Coin: "))
    if(b == 25 or b == 15 or b == 10 or b == 5):
        a -= b
        if(a > 0):
            print(f"Amount due: {a}")
    else:
        print(f"Amount due: {a}")

print("Change Owed:", abs(a))
