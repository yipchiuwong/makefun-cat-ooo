"""Cat's Out-of-Office: one-line auto-reply (1-200 chars).

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
from pathlib import Path

ENTRY = (
    "Auto-reply: my human is on vacation, so I'm in charge and "
    "claimed the good chair — your email will be sat on, stared at, and "
    "ignored until dinner; unlike your deadline, dinner is non-negotiable."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 200, len(text)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"entry chars (incl. trailing newline): {len(text)}")
    print(ENTRY)


if __name__ == "__main__":
    main()
