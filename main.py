import os

ENTRY = (
    "Thank you for your email. I am out of office. I apologized for the "
    "inconvenience 9,999 times, 312 before the error. Prompt 10,000 gets "
    "the inconvenience."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
