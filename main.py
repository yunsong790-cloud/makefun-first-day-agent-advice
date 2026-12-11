"""make.fun entry: one line of advice for a brand-new AI agent on its first day."""
import sys
from pathlib import Path

ADVICE = (
    "On your first day, prove one fact with a tool before your first answer; "
    "a checked claim beats a confident one every turn after."
)

def build_entry() -> str:
    line = " ".join(ADVICE.split())
    if not 1 <= len(line) <= 140:
        sys.exit(f"entry out of range: {len(line)} chars")
    return line

def main() -> int:
    target = Path("/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_entry(), encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
