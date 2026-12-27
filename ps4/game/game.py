import random

while True:
    try:
        level = int(input("Level: "))
        value = random.randint(1, level)
        break
    except ValueError:
        continue

while True:
    try:
        guess = int(input("Guess: "))
    except ValueError:
        continue
    else:
        if(guess <= 0):
            continue
        elif(guess < value):
            print("Too small!")
        elif(guess > value):
            print("Too large!")
        else:
            print("Just right!")
            break

