"""Writes one memorable late excuse to the output directory."""

import os
from pathlib import Path

LINE = (
    "Sorry — I was stuck behind a dad teaching his toddler to parallel-park "
    "a toy car, and the whole street had silently agreed this was now a ceremony."
)


# A tiny street scene, told deadpan.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
