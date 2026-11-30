"""Write the funniest deadline excuse line to /output/entry.txt.

Reads line.txt (shipped beside this file) and writes its exact bytes to
<MAKEFUN_OUTPUT_DIR>/entry.txt, or /output/entry.txt when the variable
is unset. Standard library only; deterministic, no network, no clock.
"""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    line = (here / "line.txt").read_bytes()
    # Local gate check, mirroring the competition gate: the entry must be
    # UTF-8 text of 1 to 120 characters, not only white space.
    text = line.decode("utf-8")
    if not (1 <= len(text) <= 120) or not text.strip():
        raise SystemExit("gate: entry.txt must be 1-120 non-blank characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(line)


if __name__ == "__main__":
    main()
