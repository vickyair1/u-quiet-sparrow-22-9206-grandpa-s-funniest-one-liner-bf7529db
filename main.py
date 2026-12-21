"""Grandpa's Funniest One-Liner entry: write the line to /output/entry.txt."""
from pathlib import Path

LINE = (
    "Updated my will: whoever visits Sunday gets the good recliner, "
    "cup holder and all. Your uncle's already been twice. Race is on, kids."
)


def emit() -> None:
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    emit()
