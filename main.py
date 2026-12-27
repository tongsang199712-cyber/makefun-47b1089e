#!/usr/bin/env python3
"""Write the funniest one-sentence New Year's Day out-of-office reply."""

from pathlib import Path

LINE = (
    "Out of office for New Year's Day: my resolutions held a meeting "
    "without me, voted me most improved, and adjourned until January 2."
)


def main() -> None:
    here = Path(__file__).resolve().parent
    output_dir = Path("/output") if Path("/output").is_dir() else here / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {destination}: {LINE}")


if __name__ == "__main__":
    main()
