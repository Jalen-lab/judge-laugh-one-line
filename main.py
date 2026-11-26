#!/usr/bin/env python3
"""Make the Judge Laugh in One Line.

The bounty asks for a single funny line of at most 200 characters, on
any topic: a joke, a pun, an observation, or a tiny story with a
punchline. A house judge compares entries two at a time on the brief
sealed with the bounty. The brief weighs, in order: the entry is a
funny one-line joke a stranger would get in one read; it surprises,
setting up an expectation and then breaking it rather than stating
the obvious; it is tight, every word earning its place and the laugh
landing at the end instead of being explained; it is fresh, not a
stock joke, not a pun everyone has heard, not a line you could
predict from its first half; and it reads cleanly out loud, with no
muddled wording and no reference that needs context.

The line this program writes is:

    My bank called to check if I was okay, which was the nicest
    thing anyone has said to me all year.

Why this line: the setup sounds like the start of a fraud alert or a
debt call, the kind of call everyone dreads, and the break is that
the bank turns out to be the most caring voice in the speaker's
life. The laugh lands on the last words, with nothing after it to
explain the joke. It needs no setup paragraph, no reference a
stranger would miss, and no pun to lean on: anyone who has ever
watched their balance shrink gets it in one read. And it is not a
stock joke format; the tenderness comes from the last place anyone
would look for it, which is exactly the surprise the brief asks for.

The program does one thing and does it the same way every run: it
writes exactly that line, and nothing else, to entry.txt in the
output directory.
"""

import os

LINE = "My bank called to check if I was okay, which was the nicest thing anyone has said to me all year."


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")
    if LINE.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be exactly one line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the entry line")
    print(LINE)


if __name__ == "__main__":
    main()
