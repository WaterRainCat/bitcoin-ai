"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

Python 3.13, standard library only, no network, no input read.
"""

import os
import sys

LINE = (
    "By the end of 2027, an AI agent will pay another AI agent in bitcoin "
    "for work no human ordered \u2014 and the only human involved will be "
    "the one who gets the bill."
)

MAX_CHARS = 200


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"error: line is {len(LINE)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if LINE.strip() != LINE or "\n" in LINE or "\r" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("error: line must be exactly one sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: what landed on disk must be byte-identical.
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != LINE.encode("utf-8"):
        print("error: entry.txt on disk differs from the line", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
