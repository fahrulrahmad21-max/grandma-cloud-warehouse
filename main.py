"""Explain a cloud engineer to Grandma in one sentence."""

OPENING = "Grandma, I'm a cloud engineer:"
JOB = "I keep other people's photos in a sky warehouse"
PUNCHLINE = "and apologize when the warehouse forgets where it put them."
LINE = f"{OPENING} {JOB} {PUNCHLINE}"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200
MAX_WORDS = 25


def validate(line: str) -> None:
    """Keep the entry inside the competition gate."""
    assert 1 <= len(line) <= MAX_CHARS
    assert len(line.split()) <= MAX_WORDS
    assert line.endswith(".")


def main() -> None:
    validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")


if __name__ == "__main__":
    main()
