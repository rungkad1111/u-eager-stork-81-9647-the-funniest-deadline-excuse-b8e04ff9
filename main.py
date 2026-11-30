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
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(line)


if __name__ == "__main__":
    main()
