from pathlib import Path

entry = (
    "My alarm clock is picketing my nightstand at 6 a.m., demanding hazard "
    "pay for unpaid overtime and a restraining order against my snooze-slapping."
)

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(entry + "\n", encoding="ascii")
print(entry)
