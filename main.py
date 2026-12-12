"""Print the first-day advice line and write it to entry.txt for judging."""

import os
from pathlib import Path


def main() -> None:
    line = (Path(__file__).resolve().parent / "line.txt").read_text(
        encoding="utf-8"
    )
    assert "\n" not in line, "line.txt must contain exactly one line"
    assert 1 <= len(line) <= 140, f"line must be 1-140 characters, got {len(line)}"
    print(line)
    # The judge reads entry.txt, so mirror the exact line there when asked.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
