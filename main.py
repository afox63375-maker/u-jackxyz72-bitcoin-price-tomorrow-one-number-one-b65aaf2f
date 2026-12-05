"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single deterministic call to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt): one exact BTC price in USD for the
Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07, plus one
sentence of reasoning naming concrete levels.
"""

import os

ENTRY_TEXT = (
    "$42,900. The bounce keeps failing at the $44,350 hourly ceiling "
    "while sellers reload above $44,000, so the close fades back toward "
    "the $41,273 flush."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
