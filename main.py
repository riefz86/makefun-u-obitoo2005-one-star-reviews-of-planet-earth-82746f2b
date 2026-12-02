"""One-Star Reviews of Planet Earth -- entry writer.

Writes a single-line, 1-star review of Planet Earth to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: the same text on every run.

Angle: a complaint about gravity, a flaw every reader has met
(dropped phone), with a clear turn — avoids the overused
"too much water / weather / humans ruined it" lines.
"""

import os

REVIEW = (
    "Gravity works great until you drop your phone, "
    "then it's suddenly the fastest thing on Earth. One star."
)


def main() -> None:
    text = REVIEW
    assert 1 <= len(text) <= 159, f"entry length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip() == text, "entry must not start or end with whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline=""
    ) as f:
        f.write(text)


if __name__ == "__main__":
    main()
