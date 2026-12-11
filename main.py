from pathlib import Path

LINE = (
    "Autofill remembers your password, phone, and mother's maiden name, "
    "but your session expired as you hit Submit — now retype those 800 words from memory, if you can remember them."
)


def main() -> None:
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
