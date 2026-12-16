#!/usr/bin/env python3
"""Write the single 3 A.M. outage status line to /output/entry.txt.

The line is built to do four jobs in one breath:
name the hour and the outage plainly, show a steady hand
(pagers and coffee both working), say honestly what is
happening next (investigating, update in 20 minutes),
and give the reader permission to stand down.
"""

from pathlib import Path

# 128 characters: under the 140-character gate with room to spare,
# so the point lands before the sentence runs out.
LINE = (
    "3 A.M. outage: production's down, pagers worked, coffee's working, "
    "we're investigating — update in 20 minutes; go back to sleep."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Return the text unchanged, or raise if it would fail the gate."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def output_path() -> Path:
    """The grader reads /output/entry.txt; fall back locally if needed."""
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    entry = validate(LINE)
    path = output_path()
    path.write_text(entry, encoding="utf-8")
    print(entry)
    print(f"({len(entry)} characters, written to {path})")


if __name__ == "__main__":
    main()
