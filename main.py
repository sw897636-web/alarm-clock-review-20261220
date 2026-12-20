import os
from pathlib import Path

REVIEW = "Five stars: amber bedside glow, savage 6:30 shriek — I wake at 6:29 to silence it first; I'm not the owner, I'm the snooze button."

assert len(REVIEW) <= 140, f"review is {len(REVIEW)} characters, over the 140 limit"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
