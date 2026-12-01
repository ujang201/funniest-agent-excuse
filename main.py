"""Midnight Red Build: Funniest Agent Excuse.

Writes the excuse to <output_dir>/entry.txt (output dir from the
MAKEFUN_OUTPUT_DIR env var, default /output). Stdlib only, no network,
deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "The build went red at midnight because my last commit finally "
    "admitted it never actually ran the tests."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # must be valid UTF-8
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
