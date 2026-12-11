import os

LINE = 'Restart required in 10s. To protect your unsaved work, we\'ve sent your draft to All Staff: "Honestly, the real problem with this project is Dave, and" Dave replied: "And?"'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
