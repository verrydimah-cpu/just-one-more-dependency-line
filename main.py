#!/usr/bin/env python3
"""Write the one-line entry for the 'Just One More Dependency' bounty."""

import os
from pathlib import Path

LINE = "I swear it's just one tiny string-padding helper — the lockfile adopted 212 orphans."


def check(text: str) -> None:
    """Gate replica: 1-200 characters, single line, non-whitespace, UTF-8."""
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 characters, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be whitespace only"
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")  # no trailing newline

    read_back = entry_path.read_text(encoding="utf-8")
    check(read_back)
    assert read_back == LINE, "entry.txt content does not match the intended line"
    print(f"entry.txt written: {len(read_back)} characters")


if __name__ == "__main__":
    main()
