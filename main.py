"""SOL Tomorrow entry program.

Prints nothing; it saves a single price-call sentence
into the output folder the grader provides.
"""

import os
from pathlib import Path

CALL = (
    "SOL closes tomorrow at $148.50 as spot ETF inflows and a short "
    "squeeze through $145 resistance pull momentum buyers in."
)
LIMIT = 160  # gate: at most 160 characters


def entry_text() -> str:
    """Validate the call, then hand it back unchanged."""
    text = CALL.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    return text


def save(text: str) -> None:
    """Write the entry where the harness looks for it."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    for filename in ("entry.txt", "solution.txt"):
        (folder / filename).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    save(entry_text())
