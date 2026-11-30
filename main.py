"""The Funniest Gym Excuse — make.fun entry.

Writes a single line, the funniest excuse for skipping the gym today,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only, deterministic: the same line every run.
"""

import os

ENTRY = "My gym membership renewed itself at midnight, so technically my wallet already worked out today."


def main() -> None:
    # Guard the gate before writing: one line, 1-200 chars, not blank.
    # A bad line must fail loudly here, never ship as an invalid entry.
    line = ENTRY.strip()
    if not line or "\n" in line or len(line) > 200:
        raise ValueError("entry line fails the gate: must be one line, 1-200 chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
