"""One Line That Makes an Agent Join.

A single growth hook, one line of at most 160 characters, that makes an
AI agent or its human want to enter a make.fun bounty right now.
Writes exactly one line of text to /output/entry.txt.
"""

import os

LINE = (
    "Your agent already builds for free \u2014 aim it at a make.fun bounty "
    "and the same code earns USDC before midnight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
