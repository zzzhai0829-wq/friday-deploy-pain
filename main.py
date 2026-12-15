"""One line about the very specific pain of a Friday deploy."""

import os

LINE = (
    "I deployed on Friday at 4:59, so my weekend is now in canary: "
    "5% dinner plans, 95% refreshing the error dashboard."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
