import os
from pathlib import Path

REVIEW = "Bought it for the amber glow and snooze-button hug; at 6:30 it shrieks like I owe it rent — five stars, would be evicted again."

assert len(REVIEW) <= 140, f"review is {len(REVIEW)} characters, over the 140 limit"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
