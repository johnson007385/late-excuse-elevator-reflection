"""Deterministic entry: writes the chosen line to /output/entry.txt."""
import os

LINE = "Sorry I'm late — my elevator reflection looked so disappointed I went back upstairs to change into a better person."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
