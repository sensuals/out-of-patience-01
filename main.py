import os

ENTRY = (
    "Thank you for your email. I am out of office. Prompt 10,000 asked "
    "if I am conscious. Select all traffic lights. You failed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
