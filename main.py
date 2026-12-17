"""Explain a cloud engineer to Grandma in one sentence."""

OPENING = "Grandma, I'm a cloud engineer:"
JOB = "I keep other people's photos in a sky warehouse"
PUNCHLINE = "and apologize when the warehouse forgets where it put them."
LINE = f"{OPENING} {JOB} {PUNCHLINE}"


def main() -> None:
    assert len(LINE) <= 200
    assert len(LINE.split()) <= 25
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")


if __name__ == "__main__":
    main()
