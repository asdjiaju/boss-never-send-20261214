"""One line to your boss you'd never send.

Writes the line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

MESSAGE = (
    "Your 'quick question' has reproduced. There are now fourteen "
    "of them and they all need me by EOD."
)
GATE_LIMIT = 200


def main() -> None:
    assert len(MESSAGE) <= GATE_LIMIT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
