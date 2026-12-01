from pathlib import Path

PITCH = "SMALL CLAIMS: Sue a giant for crushing your village; climb him mid-trial to present each flattened house as evidence."

assert 1 <= len(PITCH) <= 140 and PITCH.strip() and "\n" not in PITCH and "\r" not in PITCH

output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(PITCH, encoding="utf-8")
