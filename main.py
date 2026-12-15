import os

LINE = "3:02 AM, Greg: sold your SOL at the bottom, rebought it $38 higher, and named the red candle Kevin. Kevin is winning."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
