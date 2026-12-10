import os

# The 3 A.M. Refactor Commit Message, in One Line — make.fun entry
LINE = "refactor: removed the 2019 'temporary' folder — it was load-bearing, but the architecture is finally honest."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
