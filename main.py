import os
from pathlib import Path

REVIEW = "Five stars: lovely amber glow, yet I wake at 6:29 in dread to silence the 6:30 beep before it starts — it didn't wake me, it trained me."

assert len(REVIEW) <= 140, f"review is {len(REVIEW)} characters, over the 140 limit"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
