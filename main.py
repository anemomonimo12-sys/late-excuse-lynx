"""Write a one-line excuse for being late to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 I left on time, then my cat sat on my shoes "
    "like tiny toll booths and I had no exact change."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
