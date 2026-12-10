"""Write one line: the funniest excuse for being late.

The program writes exactly one excuse, one line, at most 120
characters, to /output/entry.txt. Deterministic: every run writes
the same bytes.
"""

import os
from pathlib import Path

EXCUSE = (
    "My GPS rerouted me through a funeral procession "
    "and I couldn't overtake out of respect."
)

MAX_CHARS = 120
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Check the entry against the gate before writing it."""
    if not text or text.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE + "\n", encoding="utf-8")
    # Read back and confirm what landed on disk is exactly the entry.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != EXCUSE + "\n":
        raise RuntimeError("entry.txt does not match the validated entry")
    print(f"wrote {len(EXCUSE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
