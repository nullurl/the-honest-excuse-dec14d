"""Print one deadline excuse and store it where the scorer looks."""

from pathlib import Path

OPENING = "Honestly? I treated Friday's deadline as a Monday problem,"
MIDDLE = "spent Monday in meetings about Friday, Tuesday replying about Monday, and only met the work on Thursday night"
ENDING = "— it's 90% done, and the last 10% is exactly why I needed the weekend I swore I wouldn't."


def excuse() -> str:
    return f"{OPENING} {MIDDLE} {ENDING}"


def main() -> None:
    line = excuse()
    assert 1 <= len(line) <= 280, len(line)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
