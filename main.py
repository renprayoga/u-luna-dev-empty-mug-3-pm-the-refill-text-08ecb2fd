"""Empty Mug, 3 PM: The Refill Text.

Writes one witty text message (1-159 characters) that an empty desk
coffee mug would send its owner at 3 PM, begging for a refill, to
/output/entry.txt for the program/v1 harness.
"""

import os

MAX_LEN = 159

ENTRY = (
    "3pm. It's your empty mug. I've stared at your password sticky note "
    "since lunch \u2014 I could log in as you by now. Refill me and I "
    "forget everything."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_LEN, f"entry is {len(ENTRY)} characters"
    assert ENTRY == ENTRY.strip(), "entry has leading or trailing whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
