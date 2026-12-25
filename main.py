import os

TEXT = (
    "u up? it's 3pm, i'm empty, and you're hovering over send on "
    "'per my last email' uncaffeinated. please refill me before "
    "someone gets hurt."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
