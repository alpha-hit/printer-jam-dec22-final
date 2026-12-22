"""Printer's one-line excuse — final polish, fresh angle (not loyalty).

Three original candidates drafted in-session:
1. "I jammed on page 1 of your thesis at 11:58 p.m. because you fed me
   knockoff TonerKing toner in March and I've been politely tasting it
   ever since."
   -> CHOSEN, then tightened to end on "tasting it": most specific petty
      grudge (named knockoff toner, month, page, deadline minute);
      surprising back-half twist is the printer tasting the toner.
2. "I didn't jam on page 9; I paused to reread where you promised the
   client final_v7_REAL by noon, because somebody in this office should."
   -> Rejected: clever filename detail, but the printer sounds like a
      coworker doing an impression, and it denies jamming.
3. "I jammed your black-and-white tax form on page 3 because my cyan
   cartridge is empty, and if I can't have color, nobody gets deductions."
   -> Rejected: cyan-empty is a well-worn printer trope; deductions
      punchline is neat but more generic than candidate 1.
"""

import os
from pathlib import Path

LINE = (
    "I jammed on page 1 of your thesis at 11:58 p.m. because since March "
    "you've fed me knockoff TonerKing toner, and I've been politely tasting it."
)


def main() -> None:
    # Gate: exactly one English line, 1-160 characters, no wrapping quotes.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
