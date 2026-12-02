# Entry program for the make.fun contest "Pitch a Game in One Line".
# The judge reads a single short line, so this script only has to drop
# that line into entry.txt inside whatever output folder the runner
# hands us. Same input every time, same bytes out.

import os
from pathlib import Path

LINE = (
    "MIRROR HEIST: rob a bank guarded by yourself — every guard "
    "replays your last run, patrolling the route you took."
)


def emit() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
