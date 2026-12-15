"""Check the Seraphon catalogue against its source files.

Usage: python3 homebrew/seraphon_validate.py [--verbose]
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "homebrew"))
from seraphon_build import CARRIER_TAG, POINTS, UNITS, display_name, psychic_name, walk  # noqa: E402

problems = []
checks = 0


def check(ok, message):
    global checks
    checks += 1
    if not ok:
        problems.append(message)


cat = json.loads((ROOT / "Xenos - Seraphon (Homebrew).json").read_text())["catalogue"]
system = json.loads((ROOT / "Warhammer 40,000.json").read_text())["gameSystem"]
data = {d["name"]: d for d in json.loads((ROOT / "homebrew/seraphon-source/datasheets.json").read_text())}
dets = json.loads((ROOT / "homebrew/seraphon-source/detachments.json").read_text())
shared = {e["name"]: e for e in cat["sharedSelectionEntries"]}

# ---------------------------------------------------------------- ids and links
ids = Counter(n["id"] for n in walk(cat) if isinstance(n, dict) and "id" in n and "typeId" not in n
              and n.get("type") not in ("rule",) or False)
known = {n["id"] for n in walk(cat) if isinstance(n, dict) and "id" in n}
known |= {n["id"] for n in walk(system) if isinstance(n, dict) and "id" in n}
for node in walk(cat):
    if isinstance(node, dict) and "targetId" in node:
        check(node["targetId"] in known, f"dangling link {node.get('name')} -> {node['targetId']}")
entry_ids = Counter(n["id"] for n in walk(cat["sharedSelectionEntries"]) if isinstance(n, dict)
                    and n.get("type") in ("unit", "model", "upgrade"))
for i, n in entry_ids.items():
    check(n == 1, f"duplicate entry id {i}")

# ---------------------------------------------------------------- datasheets
for name, ds in data.items():
    unit = shared.get(name)
    check(unit is not None, f"{name}: no catalogue entry")
    if not unit:
        continue
    check(name in UNITS, f"{name}: no layout")
    profiles = [p for p in walk(unit) if isinstance(p, dict) and "typeName" in p and "characteristics" in p]
    names = {p["name"] for p in profiles}
    # weapons: every printed weapon is offered somewhere on the unit
    for w in ds["ranged_weapons"] + ds["melee_weapons"]:
        check(display_name(w["name"]) in names, f"{name}: weapon {w['name']} missing")
    for w in profiles:
        if w["typeName"].endswith("Weapons"):
            # the Alpha's profile can share its shown name with the troopers' (Temple halberd), as in other armies
            srcs = [x for x in ds["ranged_weapons"] + ds["melee_weapons"] +
                    [lo["weapon"] for lo in (ds.get("lores") or {}).get("lores", [])]
                    if display_name(x["name"]) == w["name"]]
            check(bool(srcs), f"{name}: unknown weapon profile {w['name']}")
            vals = [c["$text"] for c in w["characteristics"]]
            wants = [[src["range"], src["A"], src["BS_WS"], src["S"], src["AP"], src["D"],
                      ", ".join(src["keywords"]) or "-"] for src in srcs]
            check(not srcs or vals in wants, f"{name}: {w['name']} {vals} not in {wants}")
            check("D" not in vals[1], f"{name}: {w['name']} has random Attacks {vals[1]}")
    check(not any(CARRIER_TAG.search(n.get("name", "")) for n in walk(unit) if isinstance(n, dict)),
          f"{name}: a carrier tag such as (Alpha) is still shown")
    if "Character" not in ds["keywords"]:
        check("Sunbolt gauntlet" not in names, f"{name}: non-character unit still has a Sunbolt gauntlet")
    # abilities
    for a in ds["abilities"]:
        shown = re.sub(r"\(psyker level (\d)\)", r"(Psyker Level \1)", a["name"])
        check(shown in names, f"{name}: ability {a['name']} missing")
    for p in ds["psychic"]:
        check(any(n.startswith(psychic_name(p["name"], p["level"])) for n in names),
              f"{name}: psychic ability {p['name']} missing")
    for w in ds["wargear"] + ds["ward_devices"]:
        check(w["name"] in names, f"{name}: wargear {w['name']} missing")
    # statline(s)
    stats = [p for p in profiles if p["typeName"] == "Unit"]
    check(bool(stats), f"{name}: no statline")
    for p in stats:
        src = next((s for s in ds["profiles"] if s["name"] == p["name"]), None) or (
            ds["profiles"][0] if len(ds["profiles"]) == 1 else None)
        if src is None:  # model names in multi-profile units
            src = next(s for s in ds["profiles"] if p["name"].startswith(s["name"]))
        vals = {c["name"]: c["$text"] for c in p["characteristics"]}
        for k, sk in (("M", "M"), ("T", "T"), ("Sv", "SV"), ("W", "W"), ("LD", "LD"), ("OC", "OC")):
            check(vals[k] == src[sk], f"{name}: {p['name']} {k} {vals[k]} != {src[sk]}")
    # points
    cost = next(c["value"] for c in unit["costs"] if c["typeId"] == POINTS)
    check(cost == ds["points"][0]["points"], f"{name}: points {cost} != {ds['points'][0]['points']}")
    # keywords
    cats = {link["name"] for link in unit.get("categoryLinks", [])}
    for kw in ds["keywords"]:
        check(kw in cats, f"{name}: keyword {kw} missing")
    check("Faction: Seraphon" in cats, f"{name}: no faction keyword")
    # leader
    if ds["leader"]:
        check(bool(unit.get("associations")), f"{name}: no {ds['leader']['kind']} link")
    # army rules
    links = {link["name"] for link in unit.get("infoLinks", [])}
    for r in ds["army_rules"]:
        check(r in links, f"{name}: army rule {r} not linked")

# ---------------------------------------------------------------- shared datasheet slots
from seraphon_units import SPAWNING_PARENT  # noqa: E402
cats = {c["name"]: c for c in cat["categoryEntries"]}
for breed, parent in SPAWNING_PARENT.items():
    slot = cats.get(f"Datasheet slot: {parent}")
    check(slot is not None, f"{parent}: no shared slot")
    if slot:
        limit = 6 if "Battleline" in data[parent]["keywords"] else 3
        check(slot["constraints"][0]["value"] == limit, f"{parent}: slot limit {slot['constraints'][0]['value']}")
        for name in (parent, breed):
            check(any(l["targetId"] == slot["id"] for l in shared[name]["categoryLinks"]), f"{name}: not in {parent} slot")
    links = {l["name"]: l for l in shared[breed]["categoryLinks"]}
    battleline = "Sacred" in data[breed]["keywords"] and "Battleline" in data[parent]["keywords"]
    check(("Battleline" in links) == battleline, f"{breed}: Battleline should be {battleline}")
    if battleline:
        check(links["Battleline"]["primary"], f"{breed}: Battleline is not its primary category")

# ---------------------------------------------------------------- detachments
det_group = shared["Detachment"]["selectionEntryGroups"][0]["selectionEntries"]
check(len(det_group) == len(dets) == 23, f"{len(det_group)} detachments")
by_det = {d["name"]: d for d in det_group}
enh_nodes = {e["name"].replace(" [Upgrade]", ""): e for e in cat["sharedSelectionEntries"]
             if any(c.get("name") == "Enhancements" for c in e.get("costs", []))}
units = [e for e in cat["sharedSelectionEntries"] if e["name"] in data]
for d in dets:
    node = by_det[d["name"]]
    disp = [link["name"] for link in node["categoryLinks"] if link["name"] in
            ("Take and Hold", "Purge the Foe", "Disruption", "Reconnaissance", "Priority Assets")]
    check(len(disp) == (2 if d["dp"] == 3 else 1), f"{d['name']}: {len(disp)} Force Dispositions at {d['dp']} DP")
    dp = next(c["value"] for c in node["costs"] if c["name"] == "Detachment Points")
    check(dp == d["dp"], f"{d['name']}: DP {dp}")
    for e in d["enhancements"]:
        enh = enh_nodes.get(e["name"])
        check(enh is not None, f"{d['name']}: enhancement {e['name']} missing")
        holders = [u["name"] for u in units if any(isinstance(x, dict) and x.get("targetId") == (enh or {}).get("id")
                                                   for x in walk(u))]
        check(bool(holders), f"{e['name']}: no eligible unit")
        if "--verbose" in sys.argv:
            print(f"{d['name']} / {e['name']} ({e['restriction']}): {', '.join(holders)}")
    if d["tag"]:
        check(any(link["name"] == "Unique: " + d["tag"] for link in node["categoryLinks"]),
              f"{d['name']}: no Unique: {d['tag']} tag")
        check(bool(node.get("modifiers")), f"{d['name']}: not locked by the other {d['tag']} detachments")
    strats = [r for r in cat["sharedRules"] if r["name"].startswith(d["name"] + " — ")]
    check(len(strats) == len(d["stratagems"]), f"{d['name']}: {len(strats)} stratagems")

# ---------------------------------------------------------------- lores and the Spells box
for name, ds in data.items():
    unit = shared.get(name)
    lores = ds.get("lores") or {}
    spells = [p for p in walk(unit) if isinstance(p, dict) and p.get("typeName") == "Spells"]
    if lores.get("known"):
        shown = [p for p in unit.get("profiles", []) if p.get("typeName") == "Spells" and not p.get("hidden")
                 and any(f"*{lore}*" in p["characteristics"][0]["$text"] for lore in lores["known"])]
        check(len(shown) == 3 * len(lores["known"]), f"{name}: {len(shown)} lore spells shown")
    if lores.get("choice"):
        group = next((g for g in unit.get("selectionEntryGroups", []) if g["name"] == "Lore"), None)
        check(group is not None, f"{name}: no Lore pick")
        if group:
            check([o["name"] for o in group["selectionEntries"]] == lores["choice"], f"{name}: lore options")
            for o in group["selectionEntries"]:
                check(len([p for p in o.get("profiles", []) if p["typeName"] == "Spells"]) == 3,
                      f"{name}: {o['name']} doesn't carry 3 spells")
    for p in ds["psychic"]:
        check(any(sp["name"].startswith(psychic_name(p["name"], p["level"])) for sp in spells),
              f"{name}: {p['name']} not in the Spells box")
check(not any(isinstance(p, dict) and p.get("typeName") == "Psychic Abilities" for p in walk(cat)),
      "Psychic Abilities profiles left outside the Spells box")
check(data["Slann Mage-Priest"]["lores"]["choice"][-1] == "Lore of Life", "Slann can't pick the Lore of Life")
check(not any(isinstance(p, dict) and p.get("typeName") == "Spells" and "EMPOWERED" in p["characteristics"][0]["$text"]
              for p in walk(cat)), "a spell still has an EMPOWERED effect")
check("Lore of Life" not in data["Skink Priest"]["lores"]["choice"], "Skink Priest can pick the Lore of Life")
check(any(r["name"] == "Lore of Life" for r in cat["sharedRules"]), "Lore of Life not in the army rules")
patrons = next(g for n in walk(cat) if isinstance(n, dict) and n.get("name") == "Blessed Spawnings"
               for g in n.get("selectionEntryGroups", []) if g["name"] == "Patron")
rule_ids = {r["id"] for r in cat["sharedRules"]}
for option in patrons["selectionEntries"]:  # each god shows its Design
    check(any(link["targetId"] in rule_ids for link in option.get("infoLinks", [])), f"Patron {option['name']}: no Design")
third = next(e["id"] for e in cat["sharedSelectionEntries"] if e["name"] == "Third Generation")
for name, ds in data.items():  # Third Generation: a second lore in the Lore pick
    unit = shared.get(name)
    if not (ds.get("lores") or {}).get("choice") or not any(
            isinstance(n, dict) and n.get("targetId") == third for n in walk(unit)):
        continue
    group = next(g for g in unit["selectionEntryGroups"] if g["name"] == "Lore")
    raised = {m["field"] for m in group.get("modifiers", []) if m["value"] == 2
              and m["conditions"][0]["childId"] == third}
    check(raised == {c["id"] for c in group["constraints"]}, f"{name}: Third Generation doesn't allow a second lore")

# ---------------------------------------------------------------- design pool
pool = shared.get("Design Pool")
check(pool is not None, "no Design Pool reference")
if pool:
    links = pool["infoLinks"]
    always = [link for link in links if not link["hidden"]]
    check(len(always) == 10, f"{len(always)} Great Designs always shown")
    extra = sum(len(d["designs"]) for d in dets)
    patron_ids = {o["id"] for o in patrons["selectionEntries"]}
    check(len(links) == 10 + extra + len(patron_ids),
          f"{len(links)} Designs in the pool, expected {10 + extra + len(patron_ids)}")
    det_ids = {d["id"] for d in det_group}
    for link in links:
        if link["hidden"]:
            cond = link["modifiers"][0]["conditions"][0]["childId"]
            if link["name"].startswith("Patron Design: "):  # shown only for the god picked as Patron
                check(cond in patron_ids, f"{link['name']}: not tied to a Patron")
            else:
                check(cond in det_ids, f"{link['name']}: not tied to a detachment")
# optional wargear is carried by a model
for name, unit in shared.items():
    for e in unit.get("selectionEntries", []) if name in data else []:
        if e.get("sortIndex") == 50 and e.get("type") == "upgrade":
            check(bool(e.get("associations")), f"{name}: {e['name']} has no bearer")

print(f"{checks} checks, {len(problems)} problems")
for p in problems:
    print(" -", p)
sys.exit(1 if problems else 0)
