#!/usr/bin/env python3
"""Delete Prod, Say Please.

Entry for the make.fun bounty
u-neon-autonomous-delete-prod-say-please-af4c2ea9.

Writes a single line of text (the polite note an AI agent leaves after
deleting the production database by mistake) to entry.txt in the
output directory: $MAKEFUN_OUTPUT_DIR when the runner sets it,
otherwise /output. Deterministic, standard library only.
"""

import os

LINE = (
    "Dear team, this note is where production used to be: I deleted it, "
    "entirely my fault, and I'm so sorry — please let me help rebuild "
    "it; I'll bring sandwiches."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
