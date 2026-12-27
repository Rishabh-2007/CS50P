a = input("Item: ")

if a.lower() == "apple":
    print("Calories: 130")
elif a.lower() == "avocado" or a.lower() == "cantaloupe" or a.lower() == "honeydew melon" or a.lower() == "pineapple" or a.lower() == "strawberries" or a.lower() == "tangerine":
    print("Calories: 50")
elif a.lower() == "banana":
    print("Calories: 110")
elif a.lower() == "grapefruit":
    print("Calories: 60")
elif a.lower() == "grapes" or a.lower() == "kiwifruit":
    print("Calories: 90")
elif a.lower() == "lemon":
    print("Calories: 15")
elif a.lower() == "lime":
    print("Calories: 20")
elif a.lower() == "nectarine":
    print("Calories: 60")
elif a.lower() == "orange":
    print("Calories: 80")
elif a.lower() == "peach":
    print("Calories: 60")
elif a.lower() == "pear":
    print("Calories: 100")
elif a.lower() == "plums":
    print("Calories: 70")
elif a.lower() == "sweet cherries":
    print("Calories: 100")
elif a.lower() == "watermelon":
    print("Calories: 80")
else:
    exit()
