#!/usr/bin/env python3
"""Archaeological: one word for this Wi-Fi, note in seven words.

The joke is a scale shift. Slow, buffering, glacial and turtle all
describe speed; this describes time instead. Pages do not load here,
they get excavated, and each one turns up as a historical artifact.
That image lands in one read, which is what a one-word entry needs.
"""
from pathlib import Path

HEADWORD = "Archaeological"
FOOTNOTE_WORDS = ["every", "page", "arrives", "as", "a", "historical",
                  "artifact"]
ENTRY_LINE = HEADWORD + " \u2014 " + " ".join(FOOTNOTE_WORDS) + "."


def output_folder() -> Path:
    shared = Path("/output")
    return shared if shared.is_dir() else Path(".")


def emit() -> None:
    # Brief limits: 180 characters total, note of eight words or fewer,
    # exactly one headword before the dash, single line throughout.
    assert len(ENTRY_LINE) <= 180
    assert len(FOOTNOTE_WORDS) <= 8
    assert HEADWORD.isalpha() and " " not in HEADWORD
    assert "\n" not in ENTRY_LINE
    folder = output_folder()
    for filename in ("entry.txt", "entry.md"):
        (folder / filename).write_text(ENTRY_LINE + "\n",
                                       encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    emit()
