"""Funniest One-Line Out-of-Office Reply.

Writes one out-of-office auto-reply, a single line, to /output/entry.txt.

The entry must be UTF-8 text of 1 to 160 characters, not only white
space, and read like a reply a real person would switch on before going
away — with the laugh landing on the first read.
"""

import os
import sys

ENTRY = (
    "Out of office: I'm on annual leave, which is corporate for "
    "'I have stopped pretending to read email'."
)

OUTPUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry must be 1-160 characters, got {len(text)}")
    if not text:
        raise SystemExit("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader reads back must be exactly this.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("round-trip mismatch")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
