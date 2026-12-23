#!/usr/bin/env python3
"""One word for Wi-Fi speed, plus a note of at most eight words.

Cliches avoided: slow, buffering, dial-up, turtle, molasses, glacial,
potato. Angle: shift the scale from speed to time - the connection is
so slow that every page arrives as an archaeological find. The note is
seven words; the whole line is 61 of 180 characters, English, clean.
"""
import os

WORD = "Archaeological"
NOTE = "every page arrives as a historical artifact"
TEXT = f"{WORD} \u2014 {NOTE}."


def main() -> None:
    assert len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT
    note = TEXT.split("\u2014", 1)[1].strip().strip(".")
    assert len(note.split()) <= 8, note
    assert " " not in WORD, WORD
    out_dir = "/output" if os.path.isdir("/output") else "."
    for name in ("entry.txt", "entry.md"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
