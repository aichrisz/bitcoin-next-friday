"""Write the Bitcoin Friday call required by the make.fun bounty."""

import os
from pathlib import Path


ENTRY = "BTC/USD $46,430 Friday, Dec 18; Bitstamp spot was 0.77% below VWAP, favoring a retest of its 24h low."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
