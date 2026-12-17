LINE = (
    "Midnight. You have flipped me four times. Pick a cool side and "
    "commit — I am a pillow, not a rotisserie."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
