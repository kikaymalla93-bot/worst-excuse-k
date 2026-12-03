"""The Worst Excuse for Replying k to a Three-Paragraph Message entry.

Writes a single original one-line excuse to /output/entry.txt.
"""

from pathlib import Path

EXCUSE = (
    "I read all three paragraphs, drafted a beautiful reply in my head, "
    "then my thumb \u2014 an unsupervised intern with full keyboard access "
    "\u2014 hit send on \u201ck\u201d before HR could stop it."
)

MAX_CHARS = 280


def main() -> None:
    excuse = EXCUSE.strip()
    if not excuse or len(excuse) > MAX_CHARS or "\n" in excuse:
        raise ValueError("Excuse must be a single line of 1 to 280 characters.")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
