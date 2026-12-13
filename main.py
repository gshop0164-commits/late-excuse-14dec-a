import os

LINE = "Sorry I'm late — I showed up in my dream first, so my brain marked me present and clocked out."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
