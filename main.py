"""The Suspiciously Punctual Bus: the late excuse, checked and written out."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
# The brief allows at most 160 characters.
MAX_CHARS = 160


def load_line() -> str:
    line = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert line and "\n" not in line, "the entry is a single line"
    assert len(line) <= MAX_CHARS, f"line over {MAX_CHARS} chars"
    return line


def run() -> None:
    line = load_line()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    run()
