import os
from pathlib import Path

# Courtroom defence: adoption, not theft.
DEFENSE = ["Your Honor,", "that last cookie looked so lonely,", "so I adopted it. It lives in my stomach now, among friends."]

def plead(parts):
    # Join the plea fragments into a single courtroom sentence.
    return " ".join(part.strip() for part in parts)

if __name__ == "__main__":
    line = plead(DEFENSE)
    assert len(line) <= 120 and "\n" not in line
    dest = Path("/output/entry.txt") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(line + "\n", encoding="utf-8")
    print(line)
