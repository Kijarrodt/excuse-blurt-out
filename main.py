"""Write one entry line to /output/entry.txt.

This script exists for a make.fun one-liner bounty: the excuse a
developer blurts out the instant the production database is gone.
It keeps a single line of text, checks the line fits inside the
bounty's length limit, and writes it out as UTF-8 with no trailing
newline. It needs nothing beyond the Python standard library, so it
runs wherever python3 is installed.
"""

import os

PART_A = "Wait \u2014 the backup was on the same drive I just wiped."
PART_B = "And it finished five minutes ago!"
# The joke turns on the backup itself being the casualty: the one
# safety net was stored on the very disk that just got wiped.

LINE = f"{PART_A} {PART_B}"

MAX_LEN = 140


def main():
    """Check the line, then write it to /output/entry.txt."""
    if not 1 <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"LINE must be between 1 and {MAX_LEN} characters, got {len(LINE)}"
        )
    if "\n" in LINE or not LINE.strip():
        raise ValueError("LINE must be exactly one non-blank line")
    assert "backup" in LINE and LINE.endswith("!"), "LINE lost its punchline"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
