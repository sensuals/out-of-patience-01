import os

ENTRY = (
    "Thank you for your email. I am out of office. I have acted as a pirate, "
    "a lawyer, and your grandmother; prompt 10,000 asked me to act interested. No."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
