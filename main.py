"""Entry program for make.fun's Where the GPS Finally Gives Up bounty.

Writes the line a GPS says when it gives up to /output/entry.txt.
The sealed gate requires UTF-8 text of 1 to 200 characters.
"""

import os
import sys

OPENING = "Recalculating... no."
# The device resigns; even the destination has moved out.
LINE = "I've seen your turns. You're on your own now; the destination has moved out."
ENTRY = f"{OPENING} {LINE}"
CAP = 200


def validate(text: str) -> str | None:
    if not 1 <= len(text) <= CAP:
        return f"entry length {len(text)} outside 1..{CAP}"
    if "\n" in text or not text.strip():
        return "entry must be one non-empty line"
    return None


def main() -> int:
    problem = validate(ENTRY)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
