def main():
    a = input("Input: ")
    print(f"Output: {shorten((a))}")


def shorten(word):
    b = ""
    for i in word:
        if i.lower() not in "aeiou":
            b += i
    return b


if __name__ == "__main__":
    main()

