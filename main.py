"""Funniest "I'm Not a Robot" Proof Wins.

Writes one sentence (19 words, inside the 25-word limit) proving the
writer is human: apologising to a mall mannequin, then checking that
nobody heard the apology to plastic — a small, specific embarrassment
no robot passing a test would claim as its own.
"""

import os

SENTENCE = (
    "I apologized to a mall mannequin I bumped into, then checked "
    "nobody had heard me say sorry to plastic."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
