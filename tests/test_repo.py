#!/usr/bin/env python3
"""Checks that need no AI and no network. Run: python3 tests/test_repo.py"""
import importlib.util
import json
import os
import sys
import tempfile
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import build  # noqa: E402

spec = importlib.util.spec_from_file_location(
    "check_numbers", os.path.join(ROOT, "skills", "so-what", "scripts", "check_numbers.py"))
check_numbers = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_numbers)

failures = []


def check(name, condition, detail=""):
    print(("ok    " if condition else "FAIL  ") + name + (("  " + detail) if detail and not condition else ""))
    if not condition:
        failures.append(name)


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as handle:
        return handle.read()


# The copies match the source.
check("SKILL.md matches SO-WHAT.md", read("skills", "so-what", "SKILL.md") == build.skill_text(),
      "run python3 tests/build.py")
check("docs/so-what.md matches SO-WHAT.md", read("docs", "so-what.md") == build.source(),
      "run python3 tests/build.py")
with zipfile.ZipFile(os.path.join(ROOT, "dist", "so-what.zip")) as archive:
    names = sorted(archive.namelist())
    check("zip holds the skill folder", "so-what/SKILL.md" in names and "so-what/scripts/check_numbers.py" in names)
    check("zip SKILL.md is current", archive.read("so-what/SKILL.md").decode("utf-8") == build.skill_text(),
          "run python3 tests/build.py")

# The instructions keep their promises in writing.
text = build.source()
for phrase in ["Invent nothing", "Change no number", "Change nothing in secret", "Leave good slides alone",
               "How you write", "any-deck test", "one-slide version", "Confirm the room", "Be the room",
               "Keep", "So what?", "Says who?", "Cut", "Still open",
               "So What? by David Reynolds, sowhat.valuecreator.io"]:
    check(f"instructions contain: {phrase}", phrase in text)
check("no em dashes in the instructions", "\u2014" not in text)

# Plugin files parse and agree on the version.
market = json.loads(read(".claude-plugin", "marketplace.json"))
plugin = json.loads(read(".claude-plugin", "plugin.json"))
check("plugin and marketplace versions agree", market["plugins"][0]["version"] == plugin["version"])
check("citation carries the same version", f"\nversion: {plugin['version']}\n" in read("CITATION.cff"))
check("citation file format is one GitHub reads", read("CITATION.cff").startswith("cff-version: 1.2.0\n"))

# The number check: what must match and what must not.
n = check_numbers.numbers_in
check("thousands separators ignored", n("£2,000") == n("2000"))
check("trailing full stop ignored", n("costs £2,000.") == n("costs £2,000"))
check("ordinals ignored", n("28th March") == n("28 March"))
check("decimals kept", n("4.5 minutes") == ["4.5"] and n("4.50") == ["4.5"])
check("percent kept apart from plain number", n("25%") != n("25"))
check("different numbers differ", n("£60,000") != n("£6,000"))

with tempfile.TemporaryDirectory() as folder:
    before, same, changed = (os.path.join(folder, x) for x in ("a.md", "b.md", "c.md"))
    open(before, "w").write("Approve £60,000 for 30 stores. Cost per store £2,000.")
    open(same, "w").write("Cost per store: £2,000\nApprove £60,000 for 30 stores")
    open(changed, "w").write("Approve £65,000 for 30 stores")
    sys.argv = ["check_numbers.py", before, same]
    check("moved numbers pass", check_numbers.main() == 0)
    sys.argv = ["check_numbers.py", before, changed]
    check("a changed number fails", check_numbers.main() == 1)
    sys.argv = ["check_numbers.py", before, changed, "--allow", "£65,000"]
    check("a number the person supplied passes", check_numbers.main() == 0)

# The example deck: the fixed version adds no number the original lacked,
# apart from the two the deck's owner supplied.
example = os.path.join(ROOT, "examples", "tills")
if os.path.exists(os.path.join(example, "after.pptx")):
    try:
        import pptx  # noqa: F401
        sys.argv = ["check_numbers.py", os.path.join(example, "before.pptx"), os.path.join(example, "after.pptx"),
                    "--allow", "10 stores", "--allow", "7 March"]
        check("example: fixed deck adds no new numbers", check_numbers.main() == 0)
        pricing = os.path.join(ROOT, "examples", "pricing")
        sys.argv = ["check_numbers.py", os.path.join(pricing, "before.pptx"), os.path.join(pricing, "after.pptx"),
                    "--allow", "45%"]
        check("pricing example: fixed deck adds no new numbers", check_numbers.main() == 0)
    except ImportError:
        print("skip  example deck check (python-pptx not installed)")

print()
if failures:
    print(f"{len(failures)} failed: " + "; ".join(failures))
    sys.exit(1)
print("All checks passed.")
