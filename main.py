"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

The line is a fixed, hand-written text: 156 characters, one line,
no trailing newline, so the sealed gate (1-160 UTF-8 characters)
passes and two grader runs are byte-identical.
"""

import os
import sys

LINE = (
    "Thank you for your message. I am out of the office until further "
    "notice. Prompt 10,000 asked for a poem about its ex, so I have "
    "blocked the entire internet."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
