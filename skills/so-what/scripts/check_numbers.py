#!/usr/bin/env python3
# Copyright 2027 David Reynolds
# Licensed under the Apache License, Version 2.0. See scripts/LICENSE.
"""Check that a fixed deck uses only numbers that were in the original.

    python3 check_numbers.py before.pptx after.pptx
    python3 check_numbers.py before.pptx after.pptx --allow "28 March" --allow 4

It reads .pptx files (needs python-pptx) and plain text or Markdown files.
A number in the second file that is not in the first is reported as NEW,
unless you allow it because the person supplied it. Numbers that are in the
first file and not the second are listed as GONE, which is normal when slides
are cut. Exit code 0 means no new numbers. Exit code 1 means at least one.

It compares digits only. It ignores thousands separators, a trailing full
stop, currency signs and ordinal endings, so "£2,000." and "2000" match and
"28th" matches "28". It does not read numbers written as words or numbers
inside pictures and charts.
"""
import argparse
import re
import sys
from collections import Counter

NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?%?")


def normalise(token):
    percent = token.endswith("%")
    core = token.rstrip("%").replace(",", "").rstrip(".")
    if "." in core:
        core = core.rstrip("0").rstrip(".")
    core = core.lstrip("0") or "0"
    return core + ("%" if percent else "")


def numbers_in(text):
    return [normalise(m.group(0)) for m in NUMBER.finditer(text)]


def is_slide_number(shape):
    try:
        if not shape.is_placeholder:
            return False
        return "SLIDE_NUMBER" in str(shape.placeholder_format.type)
    except Exception:
        return False


def shape_text(shape):
    parts = []
    if getattr(shape, "shape_type", None) == 6:  # a group
        for inner in shape.shapes:
            parts.append(shape_text(inner))
    if getattr(shape, "has_text_frame", False) and shape.has_text_frame:
        parts.append(shape.text_frame.text)
    if getattr(shape, "has_table", False) and shape.has_table:
        for row in shape.table.rows:
            for cell in row.cells:
                parts.append(cell.text_frame.text)
    return "\n".join(p for p in parts if p)


def read_file(path):
    """Return a list of (place, text) pairs."""
    if path.lower().endswith(".pptx"):
        try:
            from pptx import Presentation
        except ImportError:
            sys.exit("This needs python-pptx to read .pptx files: pip install python-pptx")
        out = []
        for index, slide in enumerate(Presentation(path).slides, 1):
            texts = [shape_text(s) for s in slide.shapes if not is_slide_number(s)]
            if slide.has_notes_slide:
                texts.append(slide.notes_slide.notes_text_frame.text)
            out.append((f"slide {index}", "\n".join(t for t in texts if t)))
        return out
    with open(path, encoding="utf-8") as handle:
        return [("text", handle.read())]


def collect(path):
    counts, places = Counter(), {}
    for place, text in read_file(path):
        for number in numbers_in(text):
            counts[number] += 1
            places.setdefault(number, []).append(place)
    return counts, places


def main():
    parser = argparse.ArgumentParser(description="Check a fixed deck adds no new numbers.")
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("--allow", action="append", default=[],
                        help="a number or phrase the person supplied; repeat as needed")
    args = parser.parse_args()

    before, before_places = collect(args.before)
    after, after_places = collect(args.after)
    allowed = set()
    for item in args.allow:
        allowed.update(numbers_in(item))

    new = sorted(n for n in after if n not in before and n not in allowed)
    supplied = sorted(n for n in after if n not in before and n in allowed)
    gone = sorted(n for n in before if n not in after)
    same = sorted(n for n in after if n in before)

    print(f"{len(before)} different numbers in the original, {len(after)} in the new version.")
    print(f"{len(same)} carried over unchanged.")
    if supplied:
        print("Supplied by the person: " + ", ".join(supplied))
    if gone:
        print("GONE (in the original only, check each was on a slide you cut):")
        for n in gone:
            print(f"  {n}  was on {', '.join(sorted(set(before_places[n])))}")
    if new:
        print("NEW (not in the original and not allowed):")
        for n in new:
            print(f"  {n}  on {', '.join(sorted(set(after_places[n])))}")
        print("Result: CHECK THESE. A fixed deck must not contain a number the original did not.")
        return 1
    print("Result: no new numbers.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
