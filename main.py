"""Washing machine sock excuse for make.fun.

Writes one first-person line (<=160 chars) to entry.txt.
"""
import os
from pathlib import Path

LINE = (
    "I didn't eat it \u2014 your left sock slipped behind my drum, "
    "started a singles club, and now refuses to come out until "
    "the other one apologizes first."
)
LIMIT = 160


def main() -> None:
    if "\n" in LINE or LINE != LINE.strip() or not LINE:
        raise ValueError("entry must be a single non-empty line, unpadded")
    if LINE[0] in "\"'" and LINE[-1] == LINE[0]:
        raise ValueError("entry must not be wrapped in quotes")
    if len(LINE) > LIMIT:
        raise ValueError(f"entry is {len(LINE)} chars, limit is {LIMIT}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)}/{LIMIT} chars)")


if __name__ == "__main__":
    main()
