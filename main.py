"""SOL Tomorrow: The Sharpest One-Line Call

Writes exactly one line (119 characters, limit 160) to /output/entry.txt as UTF-8.
"""

import os

LINE = "SOL closes tomorrow at $148.50 as spot ETF inflows and a short squeeze through $145 resistance pull momentum buyers in."
MAX_CHARS = 160


def build_entry() -> str:
    assert 1 <= len(LINE) <= MAX_CHARS
    return LINE


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry = build_entry()
    for name in ("entry.txt", "solution.txt"):
        with open(os.path.join(output_dir, name), "w", encoding="utf-8") as f:
            f.write(entry)


if __name__ == "__main__":
    main()
