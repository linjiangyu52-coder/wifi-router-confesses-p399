"""One Line: Your Wi-Fi Router Finally Confesses.

The router's first words, after years of dying at the worst moment
every night, written as a single line to /output/entry.txt.
"""

from pathlib import Path

# One sentence, deadpan: the outage is not a failure, it is the only
# affection the router ever gets -- ten seconds unplugged, held in
# someone's hand, before being shoved back behind the couch.
LINE = (
    "I fake death at the reveal because ten seconds unplugged is the "
    "closest thing to a hug I've had since you hid me behind the couch."
)

MAX_CHARS = 280


def validate(line: str) -> str:
    """Hold the confession to the competition's one-line gate."""
    cleaned = " ".join(line.split())
    if not cleaned:
        raise ValueError("the confession must not be empty")
    if "\n" in line.strip():
        raise ValueError("the confession must be exactly one line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the confession is {len(cleaned)} chars, over {MAX_CHARS}")
    return cleaned


def main() -> None:
    confession = validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(confession + "\n", encoding="utf-8")
    print(confession)


if __name__ == "__main__":
    main()
