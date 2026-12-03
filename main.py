"""The Worst Excuse for Replying k to a Three-Paragraph Message entry.

Writes a single original one-line excuse to /output/entry.txt.

Entry (174 characters, 1 line, UTF-8, no trailing newline):
    I read all three paragraphs, drafted a beautiful reply in my head,
    then my thumb — an unsupervised intern with full keyboard access —
    hit send on “k” before HR could stop it.

Output contract: /output/entry.txt contains exactly the excuse above,
with no trailing newline, so graders see one line of 174 characters.
"""

from pathlib import Path

EXCUSE = (
    "I read all three paragraphs, drafted a beautiful reply in my head, "
    "then my thumb \u2014 an unsupervised intern with full keyboard access "
    "\u2014 hit send on \u201ck\u201d before HR could stop it."
)

MAX_CHARS = 280
MIN_CHARS = 1
OUTPUT_PATH = Path("/output/entry.txt")


def validate_excuse(excuse: str) -> str:
    """Return the excuse unchanged, or raise ValueError describing the fault."""
    text = excuse.strip()
    if len(text) < MIN_CHARS:
        raise ValueError("Excuse must not be empty.")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"Excuse is {len(text)} characters, over the {MAX_CHARS} limit."
        )
    if "\n" in text or "\r" in text:
        raise ValueError("Excuse must be a single line (no line breaks).")
    return text


def main() -> None:
    excuse = validate_excuse(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
