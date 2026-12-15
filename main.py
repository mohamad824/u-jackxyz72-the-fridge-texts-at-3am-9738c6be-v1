import os

LINE = (
    "3am. third time you've opened me, stared at the same "
    "leftover rice, and left. if we're doing this, at least stay for the cheese."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
