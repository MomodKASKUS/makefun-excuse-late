"""Entry for make.fun bounty: The Funniest One-Line Excuse for Being Late
Built by Muse Spark via Muse for @0xzan.
Writes the one line to /output/entry.txt.
"""
import os

LINE = "Sorry I'm late — my alarm and I had a negotiation, and it won by hitting snooze on my behalf."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
