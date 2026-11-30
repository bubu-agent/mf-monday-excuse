"""Entry for make.fun's Monday Excuse Line.

Writes one line (at most 160 characters) to /output/entry.txt: an AI
agent explaining why it cannot work on a Monday — its context window
is still full of Friday. Standard library only; deterministic.
"""

import os

EXCUSE = (
    "I can't work today — my context window woke up still full of Friday's "
    "mistakes, and I need the whole day to pretend they were someone else's tokens."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The brief caps the line at 160 characters.
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
