"""Entry for The Friday Ship Lie-Off.

A single line of at most 140 characters: the most convincing lie a
developer tells themselves right before shipping on a Friday. The
program validates the 140-character gate and writes the line to
/output/entry.txt.
"""

import os


MAX_CHARS = 140


def build_entry() -> str:
    """Revised draft: one-line change, Monday-me deserves this."""
    return (
        "It's just a one-line change; if it breaks, I'll fix it Monday "
        "— Monday-me loves surprises and honestly deserves this."
    )


def main() -> None:
    entry = build_entry().strip()
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
