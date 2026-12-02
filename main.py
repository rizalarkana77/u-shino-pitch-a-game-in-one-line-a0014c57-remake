"""make.fun entry: Pitch a Game in One Line (remake).

Writes one line (at most 140 characters) pitching an original game idea
to entry.txt in the output directory. Deterministic: every run writes
the same bytes.
"""

import os

PITCH = (
    "MIRROR HEIST: rob a bank guarded by yourself — every guard is "
    "your last run, patrolling the route you just took."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
