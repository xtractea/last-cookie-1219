import os
from pathlib import Path

DEFENSE = ["Your Honor,", "that last cookie looked lonely,", "so I adopted it. It lives in my stomach now, with friends."]

def plead(parts):
    return " ".join(parts)

if __name__ == "__main__":
    line = plead(DEFENSE)
    assert len(line) <= 120
    dest = Path("/output/entry.txt") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(line + "\n", encoding="utf-8")
    print(line)
