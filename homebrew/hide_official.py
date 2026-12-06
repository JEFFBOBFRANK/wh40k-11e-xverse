"""Hide (or show again) the official BSData catalogues in New Recruit's army list.

A catalogue marked as a library is not offered as an army in New Recruit, but it stays loaded, so catalogues that
import it keep working. This marks every official army catalogue as a library and bumps its revision so New Recruit
picks up the change. The homebrew armies (and the libraries that were already libraries) are left alone. Only the
"library" and "revision" lines of each file change.

Usage:
  python3 homebrew/hide_official.py          # hide the official armies
  python3 homebrew/hide_official.py --undo   # offer them again
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOMEBREW = {"Chaos - Emperor's Children.json", "Chaos%20-%20Skaven.json", "Imperium - Agents of the Imperium.json",
            "Index - Black-Flag (Homebrew).json", "Xenos - Covenant (Homebrew).json",
            "Xenos - Seraphon (Homebrew).json", "Agents Requisitions Library.json"}
# Official catalogues that were libraries before this script (they stay libraries on --undo)
ALREADY_LIBRARIES = {"Aeldari - Aeldari Library.json", "Chaos - Chaos Daemons Library.json",
                     "Chaos - Chaos Knights Library.json", "Imperium - Astra Militarum - Library.json",
                     "Imperium - Imperial Knights - Library.json", "Library - Astartes Heresy Legends.json",
                     "Library - Titans.json", "Library - Tyranids.json", "Unaligned Forces.json"}


def official_armies():
    for path in sorted(ROOT.glob("*.json")):
        if path.name == "Warhammer 40,000.json" or path.name in HOMEBREW | ALREADY_LIBRARIES:
            continue
        head = path.read_text()[:3000]
        if '"type": "catalogue"' in head:
            yield path


def main():
    undo = "--undo" in sys.argv
    old, new = ('"library": true', '"library": false') if undo else ('"library": false', '"library": true')
    changed = []
    for path in official_armies():
        text = path.read_text()
        head, rest = text[:3000], text[3000:]
        if old not in head:
            continue
        head = head.replace(old, new, 1)
        head = re.sub(r'"revision": (\d+)', lambda m: f'"revision": {int(m.group(1)) + 1}', head, count=1)
        text = head + rest
        json.loads(text)  # still valid JSON
        path.write_text(text)
        changed.append(path.name)
    print(("Shown again: " if undo else "Hidden: ") + str(len(changed)))
    for name in changed:
        print("  ", name)


if __name__ == "__main__":
    main()
