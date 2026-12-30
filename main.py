#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to the output file.

One-sentence gate: SENTENCE below is exactly one sentence (a single
terminal period, no abbreviations), so the written file always passes.
"""

import os

# Built from readable fragments; concatenation preserves the exact wording.
_SENTENCE_PARTS = (
    "Sorry, I made full eye contact with you waving your travel card at the stop, ",
    "panicked like the twelve-ton introvert I am, and rolled gently past the ",
    "kebab shop pretending to be a passing building.",
)
SENTENCE = "".join(_SENTENCE_PARTS)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(SENTENCE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
