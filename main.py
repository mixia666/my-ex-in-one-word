"""Describe Your Ex in One Word - make.fun entry.

The whole entry is a single word: a verdict on an ex who took more
than you had to give, emotionally and otherwise.

    Overdraft

The program writes that one word, and nothing else, to
/output/entry.txt, where the competition's gate scorer reads it
(UTF-8 text, 1-111 characters, not only whitespace).
"""

from pathlib import Path

# The verdict. An ex, summed up as a banking term: they withdrew more
# love, time and patience than the account ever held, and left the
# balance negative. One word, no punctuation, no caption needed --
# anyone who has had an ex feels the statement arrive overdrawn.
WORD = "Overdraft"

OUTPUT_PATH = Path("/output/entry.txt")

# The gate accepts UTF-8 text of 1 to 111 characters, not only
# whitespace; the judge wants exactly one word.
MAX_CHARS = 111


def render() -> str:
    """Return the entry text, checked against the gate's rules."""
    text = WORD.strip()
    assert text, "entry must not be blank"
    assert len(text) <= MAX_CHARS, "entry is over the character cap"
    assert len(text.split()) == 1, "entry must be exactly one word"
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
