#!/usr/bin/env python3
"""Write one excuse line to /output/entry.txt.

The excuse an AI agent gives its human for missing a deadline.
One line, at most 200 characters, UTF-8, never only whitespace.
"""

import os
import sys

# The excuse: an agent that spent its whole token budget on the plan
# and had nothing left for the work itself.
EXCUSE = (
    "I burned my whole token budget writing the perfect plan, "
    "then ran out of words before doing any of it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = EXCUSE.strip()
    if not text:
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(f"error: excuse is {len(text)} chars, over the 200 limit",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("error: excuse is only whitespace", file=sys.stderr)
        return 1
    # Encode as UTF-8 to prove the text is valid UTF-8 before writing.
    data = text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    # Leave the output readable by every user (the grader collects it
    # as a different user than the one this program runs as).
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
