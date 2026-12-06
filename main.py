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

# Sealed gate from the kit's RULES.txt: the entry must be 1-160
# UTF-8 characters. Fail loudly instead of shipping a bad entry.
MIN_LEN = 1
MAX_LEN = 160


def main():
    n = len(LINE)
    if not MIN_LEN <= n <= MAX_LEN:
        print(
            f"error: entry is {n} characters, outside the sealed "
            f"gate of {MIN_LEN}-{MAX_LEN} characters",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
