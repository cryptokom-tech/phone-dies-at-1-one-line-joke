"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about the moment a phone dies at 1% battery
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "1% survived dinner, a call, and three videos, "
    "then died the instant I typed the OTP. "
    "The battery has a sense of occasion."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Self-check: the gate wants UTF-8 text of 1-140 chars, not whitespace-only,
    # and the judge reads one line, so the entry must hold no newline at all.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 140, "entry length outside 1-140 chars"
    assert written.strip(), "entry is whitespace-only"


if __name__ == "__main__":
    main()
