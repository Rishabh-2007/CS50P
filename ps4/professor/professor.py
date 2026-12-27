import random

levels = [1, 2, 3]

def main():
    score = 0
    trial = 0
    level = get_level()

    for _ in range(10):
        val1,val2 = generate_integer(level), generate_integer(level = level)
        while trial < 3:
            try:
                answer = int(input(f"{val1} + {val2} = "))
            except ValueError:
                print("EEE")
                trial += 1
                continue
            else:
                if answer == (val1 + val2):
                    score += 1
                    trial = 0
                    break
                else:
                    print("EEE")
                    trial += 1
                    continue

        if trial >= 3:
            print(f"{val1} + {val2} = {val1 + val2}")
            trial = 0

    print(f"Score: {score}")



def get_level():
    while True:
        try:
            level = int(input("Level: "))
        except ValueError:
            continue
        if level in levels:
            return level
        continue


def generate_integer(level):
    if level == 1:
        num = random.randint(0, 9)
    elif level == 2:
        num = random.randint(10, 99)
    elif level == 3:
        num = random.randint(100, 999)
    elif level not in levels:
        raise ValueError
    return num



if __name__ == "__main__":
    main()
