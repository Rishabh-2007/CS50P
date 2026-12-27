import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    url = re.search(r"<iframe[^>]*src=\"https?://(?:www\.)?youtube\.com/embed/(.+?)(?=\")", s)

    if url:
        username = url.group(1)

        return f"https://youtu.be/{username}"

...


if __name__ == "__main__":
    main()
