import os
from pathlib import Path

LINE = (
    "Texted 'love you, Mom.' Autocorrect sent 'love you, mob.' "
    "I'm not explaining the group chat."
)

assert 1 <= len(LINE) < 199, "the gate wants fewer than 199 characters"
assert "\n" not in LINE, "one line only"

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
