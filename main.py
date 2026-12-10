"""SOL Tomorrow entry: one exact price call, one catalyst.

Writes a single sentence to ``/output/entry.txt`` (or ``$OUTPUT_DIR``),
validated against the bounty gate before anything touches disk.
The call names a level, a day, and a single mechanism.
"""

import os
from pathlib import Path

# Bounty gate: 1-160 UTF-8 characters, exactly one line.
LIMIT = 160
__all__ = ["CALL", "LIMIT", "entry_text", "save"]

# Exact level + day + single mechanism: the trapped-short squeeze.
# Late shorts above $145 must cover into thin liquidity, so a
# routine retest of the breakout accelerates into a squeeze.
CALL = (
    "SOL closes tomorrow at $151.20 as the $145 breakout traps late "
    "shorts, whose forced covering into thin liquidity turns a retest "
    "into a squeeze."
)


def entry_text() -> str:
    """Return the call after checking it fits the gate exactly."""
    text = CALL.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if not text.endswith("."):
        raise ValueError("entry must be one complete sentence")
    return text


def output_folder() -> Path:
    """Resolve the grader folder, honoring $OUTPUT_DIR when set."""
    configured = os.environ.get("OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def save(text: str) -> Path:
    """Write the entry where the grader looks for it."""
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


def main() -> Path:
    """Validate the call, then save it; return the written path."""
    return save(entry_text())


if __name__ == "__main__":
    written = main()
    print(f"wrote {len(entry_text())} chars to {written}")
