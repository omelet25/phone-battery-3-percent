"""Write the phone battery's one-line verdict to /output/entry.txt."""

import os

ENTRY = (
    "I've watched you text 'on my way' from the couch all day; "
    "at 3%, I'm not dying—your credibility beat me to it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
