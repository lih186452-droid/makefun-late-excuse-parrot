import os
from pathlib import Path

EXCUSE = "Sorry I’m late. My neighbor’s parrot, Dennis, yelled “Help, it’s Gary!” I’m Gary. The cops had questions."

if __name__ == "__main__":
    output = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(EXCUSE, encoding="utf-8")
