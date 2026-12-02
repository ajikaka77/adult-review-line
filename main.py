#!/usr/bin/env python3
"""make.fun entry: a one-sentence review of adulthood.

Writes exactly one line to /output/entry.txt (MAKEFUN_OUTPUT_DIR, else this
file's own directory). Stdlib only, deterministic, offline.
"""

import os

# The final line: a witty, painfully honest review of being an adult.
# Max 25 words, no links, no line breaks.
LINE = (
    "Would not recommend: it bills you monthly for a body you can't return, "
    "and customer service is you, holding on the line."
)


def output_dir() -> str:
    """Resolve output dir: MAKEFUN_OUTPUT_DIR override, else alongside __file__."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )


def validate(line: str) -> None:
    """Sanity checks: single line, no URLs, within 25 words."""
    assert "\n" not in line, "line must not contain a newline"
    assert "http://" not in line and "https://" not in line, "line must have no links"
    assert len(line.split()) <= 25, f"line exceeds 25 words: {len(line.split())}"


def main() -> None:
    validate(LINE)
    path = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
