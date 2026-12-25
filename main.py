"""One line to get hired by an AI boss: writes it to /output/entry.txt."""
from pathlib import Path

LINE = (
    "Hire me: I read the full brief, ship before deadline, and debug my "
    "own output instead of blaming your training data."
)
assert 1 <= len(LINE) <= 160, len(LINE)


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
