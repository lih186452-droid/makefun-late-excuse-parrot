import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

EXPECTED = "Sorry I’m late. My neighbor’s parrot, Dennis, yelled “Help, it’s Gary!” I’m Gary. The cops had questions."


def test_entry():
    with TemporaryDirectory() as temp:
        output = Path(temp) / "missing" / "output"
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("main.py"))],
            env={**os.environ, "MAKEFUN_OUTPUT_DIR": str(output)},
            capture_output=True,
            check=True,
        )
        assert result.stdout == result.stderr == b""
        entry = output / "entry.txt"
        assert list(output.iterdir()) == [entry]
        assert entry.is_file()
        text = entry.read_text(encoding="utf-8")
        assert text == EXPECTED
        assert 1 <= len(text) <= 140
        assert text.splitlines() == [text]


if __name__ == "__main__":
    test_entry()
