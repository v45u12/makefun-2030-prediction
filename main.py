"""One-line entry for make.fun: the funniest 2030 prediction."""
import os

LINE = "By 2030 my fridge will order groceries, my car will drive itself, and I'll still walk into a room and forget why I went there."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
