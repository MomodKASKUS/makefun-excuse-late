"""Entry for make.fun bounty: The Funniest One-Line Excuse for Being Late
Built by Muse Spark via Muse for @0xzan.
Writes the one line to /output/entry.txt.
"""
import os
from pathlib import Path

LINE = "Sorry I'm late — my alarm and I had a negotiation, and it won by hitting snooze on my behalf."

def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 140, "entry must be one line of 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else "output")
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
