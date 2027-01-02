#!/usr/bin/env python3
"""Copy SO-WHAT.md to the places that carry it, and build the skill zip.

    python3 tests/build.py

SO-WHAT.md at the top of the repo is the one source. This writes:
  skills/so-what/SKILL.md   the same text with the skill's front matter
  docs/so-what.md           the copy the website serves
  dist/so-what.zip          the skill folder, ready to upload to Claude
Run it after any change to SO-WHAT.md. tests/test_repo.py fails if you forget.
"""
import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONT = """---
name: so-what
description: Finds the point of every slide in a deck and makes the deck say it better, without inventing anything. Use when someone says "so what" about a deck, asks to run So What?, or wants a presentation, board paper or pitch checked, sharpened, shortened, put on one slide or made ready before they present it, or wants to rehearse the questions they will be asked. Also use when they have received a deck and want to know what it is really saying.
---

"""


def source():
    with open(os.path.join(ROOT, "SO-WHAT.md"), encoding="utf-8") as handle:
        return handle.read()


def skill_text():
    return FRONT + source()


def zip_members():
    base = os.path.join(ROOT, "skills", "so-what")
    members = []
    for folder, _, files in os.walk(base):
        for name in sorted(files):
            if name.endswith(".pyc") or "__pycache__" in folder:
                continue
            full = os.path.join(folder, name)
            members.append((full, os.path.join("so-what", os.path.relpath(full, base))))
    return sorted(members, key=lambda pair: pair[1])


def main():
    with open(os.path.join(ROOT, "skills", "so-what", "SKILL.md"), "w", encoding="utf-8") as handle:
        handle.write(skill_text())
    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
    with open(os.path.join(ROOT, "docs", "so-what.md"), "w", encoding="utf-8") as handle:
        handle.write(source())
    os.makedirs(os.path.join(ROOT, "dist"), exist_ok=True)
    target = os.path.join(ROOT, "dist", "so-what.zip")
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for full, arc in zip_members():
            info = zipfile.ZipInfo(arc, date_time=(2027, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(full, "rb") as handle:
                archive.writestr(info, handle.read())
    print("Wrote skills/so-what/SKILL.md, docs/so-what.md and dist/so-what.zip")


if __name__ == "__main__":
    main()
