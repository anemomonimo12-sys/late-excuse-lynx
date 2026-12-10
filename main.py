"""Write a one-line excuse for being late to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my cat sat on my shoes like two toll booths, "
    "and she only takes exact change and compliments."
)


def validated_line(text: str) -> str:
    """Return text as a single gate-valid line (1-120 chars, non-blank)."""
    line = " ".join(text.split())
    if not 1 <= len(line) <= 120:
        raise ValueError(f"excuse must be 1-120 characters, got {len(line)}")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(validated_line(EXCUSE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
