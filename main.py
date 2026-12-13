#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason (make.fun entry).

Writes one exact BTC USD price call for next Friday plus the single
concrete reason behind it to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). Gate: 1-160 UTF-8 characters, one line.
Pure standard library, deterministic.
"""

import os

LINE = (
    "BTC closes Friday, Dec 18 at $51,400: the $571M spot-ETF inflow "
    "week, first in seven, says forced sellers are done and thin "
    "holiday books amplify the bid."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    assert LINE == LINE.strip() and "\n" not in LINE, "one clean line only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
