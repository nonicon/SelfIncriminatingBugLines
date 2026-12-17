"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one funny subject line for a software bug report whose reporter
is obviously the one at fault, to entry.txt in the output directory.
Standard library only; deterministic on every run.
"""

import os

# The line: a plausible ticket subject whose closing words give away
# that the reporter caused the whole problem without ever noticing.
LINE = (
    "Bug: My calendar shows I'm free all week since I declined every "
    "invite to protect my focus, including my own wedding"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Write only the single graded text file; produce nothing else.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
