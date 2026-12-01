"""The Funniest Gym Excuse — make.fun entry (fix v2).

Writes a single line, the funniest excuse for skipping the gym today,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only, deterministic: the same line every run.

Fix v2 line: trainer texts 'leg day', the knees file a formal HR
complaint before the author even gets out of bed — concrete named
detail, absurd twist, payoff on the last words.
"""

import os

ENTRY = "My trainer texted 'leg day' and my knees filed a formal complaint with HR before I even got out of bed."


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
