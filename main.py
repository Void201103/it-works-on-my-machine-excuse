#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single one-line excuse (146 characters, no trailing newline) to
/output/entry.txt. The line is a fixed literal, so every run produces
byte-identical output. The joke: Stripe's test card 4242 4242 4242 4242
has never once been declined — the CEO's real card was, at 9:04, live
in front of fifty investors.
"""

import hashlib
import os

LINE = (
    "It works on my machine \u2014 4242 4242 4242 4242 has never once been "
    "declined, and the CEO's real card was, at 9:04, live in front of "
    "fifty investors."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    digest = hashlib.sha256(LINE.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(LINE)} chars, sha256 {digest})")


if __name__ == "__main__":
    main()
