#!/usr/bin/env python3
"""The funniest error message for real life: the dryer and the missing sock.

Writes one line (at most 180 characters, at most 25 words) to /output/entry.txt.
"""

import os
import re

LINE = (
    "ERR_SOCK_404: The dryer returned one sock and kept the other hostage, "
    "and it is no longer answering our calls."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gates: one line, 1-180 characters, at most 25 words, a single sentence.
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must contain no newline"
    assert 1 <= len(LINE) <= 180, f"line must be 1-180 chars, got {len(LINE)}"
    assert len(LINE.split()) <= 25, (
        f"line must be at most 25 words, got {len(LINE.split())}"
    )
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        "line must be exactly one sentence ending with a period"
    )
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"
    # The line must carry a realistic deadpan error code (ERR_ prefix + digits).
    assert re.search(r"\bERR_[A-Z]+_\d+\b", LINE), (
        "line must contain a realistic error code like ERR_SOCK_404"
    )

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
