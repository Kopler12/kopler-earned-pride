"""One Line of Earned Pride — writes a single line to /output/entry.txt."""

import os

LINE = "He practiced the same three chords for a year on a borrowed guitar; tonight, at his daughter's wedding, his hands didn't shake once."


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
