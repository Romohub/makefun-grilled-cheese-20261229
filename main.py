import os
from pathlib import Path

ENTRY = "Butter outsides of two 12mm sourdough slices (5g each), fill with 45g grated Gruyere, 30g aged cheddar and 5g Dijon, griddle at 150C 3 min/side under lid, rest 1 min on a rack, slice once."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
