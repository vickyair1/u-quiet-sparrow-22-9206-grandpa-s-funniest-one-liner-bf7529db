"""Grandpa's Funniest One-Liner entry.

Writes the one-line text to /output/entry.txt (the path the sealed
scorer reads). Falls back to ./entry.txt only when /output is not
writable, e.g. a local smoke run outside the sandbox.
"""
import os

LINE = (
    "Updated my will: whoever visits Sunday gets the good recliner, "
    "cup holder and all. Your uncle's already been twice. Race is on, kids."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
