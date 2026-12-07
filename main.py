#!/usr/bin/env python3
"""make.fun entry: Your Cat's Name and Why It's Called That: One Line (u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0).

Writes one text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only. Original work, MIT licensed.
"""
import os
import sys

ENTRY = 'Chairman Meow — because he claimed the warmest chair in the house on day one and has held the seat, unopposed, for six years.'
LIMIT = 280

TARGET = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def gate(text):
    if not text.strip():
        raise SystemExit("gate: blank entry refused")
    if text != text.strip():
        raise SystemExit("gate: leading/trailing whitespace refused")
    if len(text) > LIMIT:
        raise SystemExit("gate: over the char limit: %d > %d" % (len(text), LIMIT))
    if "\n" in text or "\r" in text:
        raise SystemExit("gate: must be a single line")
    return text


def emit():
    out_dir = os.path.dirname(TARGET)
    os.makedirs(out_dir, exist_ok=True)
    tmp = TARGET + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(gate(ENTRY))
    os.replace(tmp, TARGET)


def confirm():
    with open(TARGET, encoding="utf-8") as fh:
        landed = fh.read()
    assert landed == ENTRY, "confirm: file differs from ENTRY"
    sys.stderr.write("sealed %d/%d chars\n" % (len(landed), LIMIT))


if __name__ == "__main__":
    emit()
    confirm()
