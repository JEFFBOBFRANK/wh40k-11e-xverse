"""Build the Seraphon 11th-edition homebrew catalogue for New Recruit.

Sources: homebrew/seraphon-source (datasheets.json and detachments.json extracted from "Seraphon for 40K 11e —
Homebrew Rules" by seraphon-tools/extract.py; army_rules.md written from the same document), the unit layouts in
seraphon_units.py and the game system. The layout follows the Covenant and Skaven catalogues.

Usage:
  python3 homebrew/seraphon_build.py --source homebrew/seraphon-source --system 'Warhammer 40,000.json' \
      --output 'Xenos - Seraphon (Homebrew).json'
"""
import argparse
import hashlib
import json
import re
import sys
from collections import OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from datasheet_format import add_ability, core_rules, detachment_point_counter, rule_link, weapon_rules  # noqa: E402
from seraphon_units import EFFECTS_DET, EFFECTS_ENH, ENH_ELIGIBLE, REPEAT_COST, SPAWNING_PARENT, UNITS  # noqa: E402
from skaven_build import format_subrules  # noqa: E402

REVISION = 36
NAME = "Xenos - Seraphon (Homebrew)"
POINTS = "51b2-306e-1021-d207"
ENHANCEMENT_SLOT = "f759-1bc4-cb3a-f0d2"
DP = "82ae-1066-5107-6ae0"
CONFIGURATION = "4ac9-fd30-1e3d-b249"
REFERENCE = "eef1-be80-500a-edfc"
BATTLE_SIZES = [("d62d-db22-4893-4bc0", 1000), ("baf8-997f-e323-a090", 2000), ("4204-82d0-908c-a62a", 3000)]
# Battle Size > "Override points limit?" > "Points limit": its count is the army's points limit (500+, steps of 250)
OVERRIDE_LIMIT = "c6ea-562c-984f-6c25"
POINTS_LIMIT = "83ac-f5e5-d3da-5441"
OVERRIDE_RANGE = range(500, 10001, 250)
ARMY_RULES = ["The Great Plan", "Astromancy", "The Great Designs", "The Geomantic Web", "Reptilian Construct",
              "Celestial Sorcery", "Lore of the Heavens", "Lore of Beasts", "Lore of Life", "Spawnings",
              "Species Abilities"]
# The Spells box on each PSYKER (as the Skaven catalogue's): its datasheet spells and the spells of its lores
SPELLS_TYPE = dict(id="9b4e-7c21-5a3f-d806", name="Spells",
                   characteristicTypes=[dict(id="9b4e-7c21-5a3f-d807", name="Description")])
THIRD_GENERATION = "Third Generation"  # Eternal Starhost: a Slann picks a second lore
DATASHEET_RULES = {"Reptilian Construct", "Celestial Sorcery"}  # linked on the datasheets that print them
SACRED_HOST = "Sacred Host"
BLESSED_DET = "Blessed Spawnings"
BLESSED_MAX = 3
PATRONS = ["Chotec (The Great Sun)", "Itzl (The Primal Stampede)", "Quetzl (The Shield of Quetzl)",
           "Sotek (The Serpent's Coil)", "Tepok (Comet's Fall)"]


def nid(key):
    digest = hashlib.sha256(f"seraphon-11e:{key}".encode()).hexdigest()[:16]
    return "-".join(digest[i:i + 4] for i in range(0, 16, 4))


def constraint(cid, kind, value, scope="parent", field="selections", child=False, forces=False):
    c = dict(id=cid, type=kind, value=value, scope=scope, field=field, shared=True, includeChildSelections=child)
    if forces:
        c["includeChildForces"] = True
    return c


def selected(child, scope="force", kind="atLeast", value=1, field="selections"):
    return dict(childId=child, field=field, scope=scope, type=kind, value=value, shared=True,
                includeChildSelections=True)


def entry(eid, name, kind="upgrade", **extra):
    node = dict(name=name, id=eid, type=kind, hidden=False)
    node["import"] = True
    node.update(extra)
    return node


def walk(node):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from walk(value)


def split_option(option):
    """'A + B' -> [A, B]; 'Label = A + B' names a package by its label."""
    if " = " in option:
        option = option.split(" = ", 1)[1]
    return [p.strip() for p in option.split(" + ")]


# The document tags some weapons with their carrier or grip, e.g. "Celestite warblade (Alpha)" or "Moon-hammer
# (two-handed)". New Recruit shows the plain weapon name, as the other armies do; the model already says who carries it.
# The tags stay in the source names, which keep the entry ids (and saved lists) unchanged.
CARRIER_TAG = re.compile(r" \((?:Alpha|two-handed|Chief|Coilmaster|Salamander|Handler|Razordon|crew)\)")


def display_name(name):
    return CARRIER_TAG.sub("", name)


def option_name(option):
    if " = " in option:
        return display_name(option.split(" = ", 1)[0].strip())
    parts = [display_name(part) for part in split_option(option)]
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


def sections(text, level="## "):
    out, name, lines = [], None, []
    for line in text.splitlines():
        if line.startswith(level):
            if name is not None or any(x.strip() for x in lines):
                out.append((name, lines))
            name, lines = line[len(level):].strip(), []
        else:
            lines.append(line)
    out.append((name, lines))
    return out


def psychic_name(name, level):
    return f"{name} (Psychic Level {level})"


def change_value(char, text, change):
    """A characteristic after one change, or None if the change does nothing to it."""
    if char == "Keywords":
        if text in ("-", ""):
            return change
        return None if change.casefold() in text.casefold() else text + ", " + change
    if char == "InSv":
        cur = re.match(r"^(\d)\+$", text)
        if change == "improve":
            return "5+" if not cur else f"{max(4, int(cur.group(1)) - 1)}+"
        if change == "improve-only":
            return f"{max(4, int(cur.group(1)) - 1)}+" if cur else None
        return change if not cur or int(cur.group(1)) > int(change[0]) else None
    if isinstance(change, str):
        return change
    if char == "AP":  # improve by `change`
        return str(int(text) - change) if re.fullmatch(r"-?\d+", text) else None
    if char in ("M", "Range"):
        m = re.match(r'^(\d+)"$', text)
        return f'{int(m.group(1)) + change}"' if m else None
    if text.isdigit():
        return str(int(text) + change)
    m = re.match(r"^(\d*)D(\d)(?:\+(\d+))?$", text)
    return f"{m.group(1)}D{m.group(2)}+{int(m.group(3) or 0) + change}" if m else None


def profile_matches(profile, which):
    if not which:
        return True
    if which.startswith("kw:"):
        return which[3:].casefold() in profile["characteristics"][-1].get("$text", "").casefold()
    if which.startswith("has:"):
        return which[4:].casefold() in profile["name"].casefold()
    return profile["name"] in which.split("|")


def unit_matches(ds, spec):
    kws = set(ds["keywords"])
    if spec.get("names"):
        return ds["name"] in spec["names"]
    return all(k in kws for k in spec.get("all", [])) and (not spec.get("any") or bool(kws & set(spec["any"])))


def apply_effects(b, units, enhancements):
    """Show Enhancement, Upgrade and detachment effects on the datasheets (EFFECTS_ENH, EFFECTS_DET). Changes to one
    characteristic from several sources stack: one modifier per combination, the fullest combination applied last."""
    from itertools import combinations
    enh_ids = {e["name"].replace(" [Upgrade]", ""): e["id"] for e in enhancements}
    sources, simple = OrderedDict(), []

    def add(unit, effects, cond):
        for eff in effects:
            if eff[0] in ("keyword", "ability", "text", "hide"):
                simple.append((unit, eff, cond))
                continue
            kind, char, change, *which = eff
            hits = 0
            for sub in list(walk(unit)):
                for prof in sub.get("profiles", []) if isinstance(sub, dict) else []:
                    if prof.get("typeName") != kind or not profile_matches(prof, which[0] if which else None):
                        continue
                    ch = next(c for c in prof["characteristics"] if c["name"] == char)
                    sources.setdefault((prof["id"], char), dict(prof=prof, ch=ch, items=[]))["items"].append(
                        (cond, change))
                    hits += 1
            if not hits:
                b.log.append(f"{unit['name']}: no {kind} {which[0] if which else ''} for {eff}")

    for name, effects in EFFECTS_ENH.items():
        eid = enh_ids[name]
        for unit in units:
            if any(isinstance(n, dict) and n.get("targetId") == eid for n in walk(unit)):
                add(unit, effects, selected(eid, scope=unit["id"]))
    for det, rules in EFFECTS_DET.items():
        cond = selected(b.det_ids[det], scope="roster")
        for spec, effects in rules:
            for unit in units:
                if unit_matches(b.data[unit["name"]], spec):
                    add(unit, effects, cond)
    for src in sources.values():
        base, items, mods = src["ch"].get("$text", "-"), src["items"], []
        for size in range(1, len(items) + 1):
            for combo in combinations(items, size):
                value = base
                for _, change in combo:
                    new = change_value(src["ch"]["name"], value, change)
                    if new is not None:
                        value = new
                if value != base:
                    mods.append(dict(field=src["ch"]["typeId"], type="set", value=value,
                                     conditions=[c for c, _ in combo]))
        src["prof"].setdefault("modifiers", []).extend(mods)
    for unit, eff, cond in simple:
        unhide = [dict(field="hidden", type="set", value=False, conditions=[cond])]
        if eff[0] == "keyword":
            cat_id, _ = b.category(eff[1])
            if eff[1] not in b.data[unit["name"]]["keywords"]:
                unit.setdefault("modifiers", []).append(dict(type="add", field="category", value=cat_id,
                                                             conditions=[cond]))
        elif eff[0] == "ability":
            printed = eff[1]
            rule = b.sys_rules.get(printed.casefold()) or b.sys_rules[re.sub(r"\s+\S+$", "", printed).casefold()]
            if any(link.get("targetId") == rule["id"] for link in unit.get("infoLinks", [])):
                continue
            link = dict(id=nid(unit["id"] + ":granted:" + printed + cond["childId"]), name=rule["name"],
                        targetId=rule["id"], type="rule", hidden=True, modifiers=list(unhide))
            if printed != rule["name"]:
                link["modifiers"].append(dict(field="name", type="set", value=printed))
            unit.setdefault("infoLinks", []).append(link)
        elif eff[0] == "text":
            prof = b.text_profile("Abilities", nid(unit["id"] + ":granted:" + eff[1]), eff[1], eff[2], hidden=True)
            prof["modifiers"] = unhide
            unit.setdefault("profiles", []).append(prof)
        elif eff[0] == "hide":
            for sub in list(walk(unit)):
                for prof in sub.get("profiles", []) if isinstance(sub, dict) else []:
                    if prof.get("typeName") == "Abilities" and prof["name"].startswith(eff[1]):
                        prof.setdefault("modifiers", []).append(dict(field="hidden", type="set", value=True,
                                                                     conditions=[cond]))


class Builder:
    def __init__(self, source, system):
        self.source = Path(source)
        self.system = system["gameSystem"]
        self.data = OrderedDict((d["name"], d) for d in json.loads((self.source / "datasheets.json").read_text()))
        self.dets = json.loads((self.source / "detachments.json").read_text())
        self.sys_types = {t["name"]: t for t in self.system["profileTypes"]}
        self.sys_categories = {c["name"].casefold(): c for c in self.system["categoryEntries"]}
        self.sys_rules = {r["name"].casefold(): r for r in self.system["sharedRules"]}
        self.categories = OrderedDict()
        self.rules = OrderedDict()
        self.enh_count = nid("cost:enhancement-or-upgrade")
        self.det_ids = {d["name"]: nid("detachment:" + d["name"]) for d in self.dets}
        self.log = []
        self.slot_cats = {}  # datasheet -> its shared Sacred/Blessed slot category
        self.model_ids = {}  # (unit id, model type) -> entry ids of that type and its weapon variants
        # A Sacred breed of a Battleline datasheet is Battleline too (Albino Saurus, Red Crested Skinks)
        for breed, parent in SPAWNING_PARENT.items():
            kws = self.data[breed]["keywords"]
            if "Sacred" in kws and "Battleline" in self.data[parent]["keywords"] and "Battleline" not in kws:
                kws.insert(kws.index("Infantry") + 1, "Battleline")
                self.data[breed]["role"] = "Battleline"

    # ------------------------------------------------------------ categories, rules, profiles
    def category(self, name, hidden=False):
        key = name.casefold()
        if key in self.sys_categories and not hidden:
            c = self.sys_categories[key]
            return c["id"], c["name"]
        if key not in self.categories:
            self.categories[key] = dict(name=name, id=nid("category:" + name), hidden=hidden)
        return self.categories[key]["id"], name

    def cat_link(self, owner, name, primary=False, hidden=False):
        cid, shown = self.category(name, hidden=hidden)
        return dict(name=shown, id=nid(owner + ":cat:" + cid), targetId=cid, primary=primary, hidden=False)

    def rule(self, name, description):
        rid = nid("rule:" + name)
        self.rules[name] = dict(name=name, id=rid, hidden=False, description="\n\n" + description.strip())
        return self.rules[name]

    def unit_profile(self, pid, name, stats, inv=None):
        kind = self.sys_types["Unit"]
        values = dict(M=stats["M"], T=stats["T"], Sv=stats["SV"], W=stats["W"], LD=stats["LD"], OC=stats["OC"],
                      InSv=inv if inv is not None else stats.get("INV") or "-")
        return dict(id=pid, name=name, hidden=False, typeId=kind["id"], typeName="Unit",
                    characteristics=[dict(name=c["name"], typeId=c["id"], **{"$text": values[c["name"]]})
                                     for c in kind["characteristicTypes"]])

    def weapon_profile(self, pid, weapon, ranged):
        kind = self.sys_types["Ranged Weapons" if ranged else "Melee Weapons"]
        keywords = ", ".join(weapon["keywords"]) or "-"
        values = [weapon["range"], weapon["A"], weapon["BS_WS"], weapon["S"], weapon["AP"], weapon["D"], keywords]
        return dict(id=pid, name=display_name(weapon["name"]), hidden=False, typeId=kind["id"], typeName=kind["name"],
                    characteristics=[dict(name=c["name"], typeId=c["id"], **{"$text": v})
                                     for c, v in zip(kind["characteristicTypes"], values)])

    def text_profile(self, kind_name, pid, name, text, hidden=False):
        kind = self.sys_types[kind_name]
        c = kind["characteristicTypes"][0]
        return dict(id=pid, name=name, hidden=hidden, typeId=kind["id"], typeName=kind_name,
                    characteristics=[dict(name=c["name"], typeId=c["id"], **{"$text": text.strip()})])

    # ------------------------------------------------------------ wargear
    def weapons_of(self, ds):
        found = OrderedDict()
        for w in ds["ranged_weapons"]:
            found.setdefault(w["name"], [(w, True)])
        for w in ds["melee_weapons"]:
            found.setdefault(w["name"], [(w, False)])
        return found

    def resolve(self, ds, item):
        """An item -> ('weapon', [(weapon, ranged)]), ('gear', name, text) or ('psychic', name, text)."""
        weapons = self.weapons_of(ds)
        if item in weapons:
            return ("weapon", weapons[item])
        multi = [w for name, ws in weapons.items() for w in ws if re.match(re.escape(item) + r" [–-] ", name)]
        if multi:
            return ("weapon", multi)
        for g in ds["wargear"] + ds["ward_devices"]:
            if g["name"].casefold() == item.casefold():
                return ("gear", g["name"], g["text"])
        for p in ds["psychic"]:
            if p["name"] == item:
                return ("psychic", psychic_name(p["name"], p["level"]), p["text"])
        raise ValueError(f"{ds['name']}: cannot resolve '{item}'")

    def gear_entry(self, owner, option, ds, fixed=False, cost=0):
        """An upgrade carrying one or more weapons, wargear items or psychic abilities ('A + B' takes both)."""
        eid = nid(owner + ":gear:" + option)
        node = entry(eid, option_name(option), profiles=[])
        for part in split_option(option):
            found = self.resolve(ds, part)
            if found[0] == "weapon":
                for weapon, ranged in found[1]:
                    node["profiles"].append(self.weapon_profile(nid(eid + ":" + weapon["name"]), weapon, ranged))
            elif found[0] == "gear":
                node["profiles"].append(self.text_profile("Abilities", nid(eid + ":ability:" + found[1]), found[1],
                                                          found[2]))
                m = re.search(r"bearer has an? (\d\+) invulnerable save", found[2])
                if m:
                    node["_inv"] = m.group(1)
            else:
                node["profiles"].append(self.spell_profile(nid(eid + ":psychic:" + found[1]), found[1], found[2]))
        node["constraints"] = [constraint(nid(eid + ":max"), "max", 1)]
        if fixed:
            node["constraints"].insert(0, constraint(nid(eid + ":min"), "min", 1))
        if cost:
            node["costs"] = [dict(name="pts", typeId=POINTS, value=cost)]
        return node

    def group_label(self, spec, ds):
        """Alpha picks read as the other armies' do: "Melee weapon" or "Ranged weapon" (the id keeps the old label)."""
        label = spec["label"]
        if label == "Alpha ranged weapon":
            return "Ranged weapon"
        if label in ("Alpha melee weapon", "Coilmaster melee weapon"):
            return "Melee weapon"
        if label != "Alpha weapon":
            return label
        kinds = {ranged for option in spec["options"] for part in split_option(option)
                 for kind, *found in [self.resolve(ds, part)] if kind == "weapon" for _, ranged in found[0]}
        return {frozenset([True]): "Ranged weapon", frozenset([False]): "Melee weapon"}.get(frozenset(kinds), "Weapon")

    def choice_group(self, owner, spec, ds):
        gid = nid(owner + ":choice:" + spec["label"])
        options = [self.gear_entry(gid, o, ds, cost=spec["costs"].get(o, 0)) for o in spec["options"]]
        group = dict(name=self.group_label(spec, ds), id=gid, hidden=False, selectionEntries=options,
                     constraints=[constraint(nid(gid + ":min"), "min", spec["min"]),
                                  constraint(nid(gid + ":max"), "max", spec["max"])])
        if spec["min"]:
            group["defaultSelectionEntryId"] = options[0]["id"]
        return group

    def spell_profile(self, pid, name, text, hidden=False):
        c = SPELLS_TYPE["characteristicTypes"][0]
        return dict(id=pid, name=name, hidden=hidden, typeId=SPELLS_TYPE["id"], typeName="Spells",
                    characteristics=[dict(name=c["name"], typeId=c["id"], **{"$text": text.strip()})])

    def lore_profiles(self, owner, lore, hidden=False):
        return [self.spell_profile(nid(owner + ":lore:" + lore + ":" + name), name, f"*{lore}*<br>" + "<br>".join(parts),
                                   hidden=hidden) for name, parts in self.lores[lore]]

    def lore_group(self, owner, ds):
        """The model's lore, picked when you muster the army: each option carries its three spells."""
        gid = nid(owner + ":choice:Lore")
        options = []
        for lore in ds["lores"]["choice"]:
            oid = nid(gid + ":" + lore)
            options.append(entry(oid, lore, profiles=self.lore_profiles(oid, lore),
                                 constraints=[constraint(nid(oid + ":max"), "max", 1)]))
        low, high = constraint(nid(gid + ":min"), "min", 1), constraint(nid(gid + ":max"), "max", 1)
        low["message"] = "Pick 1 lore (2 with Third Generation)."
        return dict(name="Lore", id=gid, hidden=False, selectionEntries=options, defaultSelectionEntryId=options[0]["id"],
                    constraints=[low, high])

    def read_lores(self):
        """army_rules.md -> {lore: [(spell name, [WHEN/TARGET/EFFECT lines])]}"""
        self.lores = OrderedDict()
        text = (self.source / "army_rules.md").read_text()
        for heading, lines in sections(text):
            if not heading or not heading.startswith("Lore of "):
                continue
            for spell, spell_lines in sections("\n".join(lines), level="#### "):
                if spell is None:
                    continue
                parts = [f"**{m.group(1)}:** {m.group(2).strip()}" for m in
                         (re.match(r"^-\s*\*\*(WHEN|TARGET|EFFECT):\*\*\s*(.+)$", line.strip())
                          for line in spell_lines) if m]
                assert len(parts) == 3 and "EMPOWERED" not in "\n".join(spell_lines), spell
                self.lores.setdefault(heading, []).append((spell, parts))
        assert sorted(self.lores) == ["Lore of Beasts", "Lore of Life", "Lore of the Heavens"], list(self.lores)

    def model_entry(self, mid, name, ds, prof, fixed, choices, spec, kind="model"):
        """One model with fixed wargear and choice groups (a character, a monster, a unit's Alpha)."""
        node = entry(mid, name, kind, profiles=[], selectionEntries=[], selectionEntryGroups=[])
        node["selectionEntries"] = [self.gear_entry(mid, item, ds, fixed=True) for item in fixed]
        node["selectionEntryGroups"] = [self.choice_group(mid, c, ds) for c in choices]
        inv = next((spec["inv"][i] for i in fixed if i in spec["inv"]), None)
        profile = self.unit_profile(nid(mid + ":profile"), name, prof, inv=inv)
        node["profiles"].append(profile)
        ids = {}
        for c, g in zip(choices, node["selectionEntryGroups"]):
            for option, e in zip(c["options"], g["selectionEntries"]):
                ids[option] = e["id"]
                new_inv = spec["inv"].get(option) or e.get("_inv")
                if new_inv:  # a Star-buckler (4+), or a weapon that replaces the jade shield
                    insv = next(ch for ch in profile["characteristics"] if ch["name"] == "InSv")
                    profile.setdefault("modifiers", []).append(dict(field=insv["typeId"], type="set", value=new_inv,
                                                                    conditions=[selected(e["id"], scope=mid)]))
        mods = []
        for option, others in spec["exclude"]:
            if option not in ids:
                continue
            shown = [option_name(o) for o in others]
            mods.append(dict(type="add", field="error",
                             value=f"{option_name(option)} cannot be taken with a {' or '.join(shown)}.",
                             conditionGroups=[dict(type="and", conditions=[selected(ids[option], scope=mid)],
                                                   conditionGroups=[dict(type="or", conditions=[
                                                       selected(ids[o], scope=mid) for o in others])])]))
        if mods:
            node["modifiers"] = mods
        for key in ("selectionEntries", "selectionEntryGroups"):
            if not node[key]:
                del node[key]
        return node

    def keyword_options(self, node, spec):
        """Options that give the unit a keyword (Ley anchor, Ley-engine: GEOMANTIC)."""
        for sub in list(walk(node)):
            if not isinstance(sub, dict) or sub.get("type") != "upgrade":
                continue
            for option, kw in spec["keyword"].items():
                if sub.get("name") == option_name(option):
                    cat_id, _ = self.category(kw)
                    node.setdefault("modifiers", []).append(dict(type="add", field="category", value=cat_id,
                                                                 conditions=[selected(sub["id"], scope=node["id"])]))

    # ------------------------------------------------------------ keywords and abilities
    def keywords(self, owner, ds, primary):
        links = [self.cat_link(owner, primary, primary=True)]
        extra = []
        if ds["keyword_note"]:  # "Skink Handlers only: Infantry, Skink" - the unit has its models' keywords
            extra = [k.strip() for k in ds["keyword_note"].split(":", 1)[1].split(",")]
        for kw in ds["keywords"] + extra:
            if kw.casefold() != primary.casefold():
                links.append(self.cat_link(owner, kw))
        links.append(self.cat_link(owner, "Faction: Seraphon"))
        seen, out = set(), []
        for link in links:
            if link["targetId"] not in seen:
                seen.add(link["targetId"])
                out.append(link)
        return out

    def add_abilities(self, node, ds, spec):
        for item in ds["core"]:
            try:
                core_rules(node, self.system, item)
            except ValueError:
                base = re.sub(r"\s+(\d*D\d+(\+\d+)?|\d+[+\"]?)$", "", item)
                rule = self.sys_rules.get(base.casefold())
                if rule:
                    rule_link(node, rule, item)
                else:
                    add_ability(node, self.system, item, item)
                    self.log.append(f"{ds['name']}: core rule '{item}' has no game system rule")
        for name in ds["army_rules"]:
            rule_link(node, self.rules[name])
        for a in ds["abilities"]:
            name = re.sub(r"\(psyker level (\d)\)", r"(Psyker Level \1)", a["name"])
            add_ability(node, self.system, name, a["text"])
        for gear in spec.get("unit_gear", []):
            _, name, text = self.resolve(ds, gear)
            add_ability(node, self.system, name, text)
        for p in ds["psychic"]:
            if p["lore"]:  # picked with the model's lore
                continue
            pname = psychic_name(p["name"], p["level"])
            text = (f"*{ds['psychic_note']} only*<br>" if ds["psychic_note"] else "") + p["text"]
            node.setdefault("profiles", []).append(self.spell_profile(nid(node["id"] + ":psychic:" + p["name"]), pname,
                                                                      text))
        for lore in (ds.get("lores") or {}).get("known", []):
            node.setdefault("profiles", []).extend(self.lore_profiles(node["id"], lore))
        if ds["leader"]:
            kind = ds["leader"]["kind"]
            body = "This model can be attached to the following units:\n\n" + "\n".join(
                "■ " + t.upper() for t in ds["leader"]["units"])
            rule_link(node, self.sys_rules[kind.casefold()])
            add_ability(node, self.system, kind, body)
        if ds["transport"]:
            kind = self.sys_types["Transport"]
            c = kind["characteristicTypes"][0]
            node.setdefault("profiles", []).append(dict(
                id=nid(node["id"] + ":transport"), name=ds["name"], hidden=False, typeId=kind["id"],
                typeName="Transport", characteristics=[dict(name=c["name"], typeId=c["id"],
                                                            **{"$text": ds["transport"]})]))
        notes = [f"Keywords: {', '.join(ds['keywords'])}." + (f" {ds['keyword_note']}." if ds["keyword_note"] else ""),
                 "Faction: Seraphon."]
        if ds["composition"]:
            notes.insert(0, "Unit composition: " + ds["composition"])
        if ds["spawning"]:
            notes.insert(0, f"Spawning: {ds['spawning']}.")
        node.setdefault("profiles", []).append(self.text_profile("Abilities", nid(node["id"] + ":keywords"),
                                                                 "Printed Keywords and Notes", " ".join(notes),
                                                                 hidden=True))

    def link_weapon_rules(self, node):
        weapon_rules(node, self.system)
        close_quarters = self.sys_rules.get("close-quarters")
        for sub in list(walk(node)):
            if not isinstance(sub, dict):
                continue
            weapons = [p for p in sub.get("profiles", []) if p.get("typeName", "").endswith("Weapons")]
            text = ", ".join(p["characteristics"][-1]["$text"] for p in weapons)
            if close_quarters and re.search(r"(^|, )Close-Quarters(,|$)", text):
                rule_link(sub, close_quarters)

    # ------------------------------------------------------------ datasheets
    def datasheet(self, name):
        ds, spec = self.data[name], UNITS[name]
        unit_id = nid("unit:" + name)
        primary = ds["role"]
        if spec["single"]:
            fixed = spec["fixed"]
            if fixed is None:
                fixed = list(self.weapons_of(ds))
                fixed = list(dict.fromkeys(re.sub(r" [–-] .*$", "", f) for f in fixed))
            node = self.model_entry(unit_id, name, ds, ds["profiles"][0], fixed, list(spec["choices"]), spec)
            if spec["lores"]:
                node.setdefault("selectionEntryGroups", []).append(self.lore_group(unit_id, ds))
            node["costs"] = [dict(name="pts", typeId=POINTS, value=ds["points"][0]["points"])]
        else:
            node = entry(unit_id, name, "unit", profiles=[], selectionEntries=[], selectionEntryGroups=[],
                         modifiers=[])
            self.squad(node, ds, spec)
        self.keyword_options(node, spec)
        node["categoryLinks"] = self.keywords(unit_id, ds, primary)
        copies = 1 if primary == "Epic Hero" else 6 if "Battleline" in ds["keywords"] else 3
        node.setdefault("constraints", []).append(constraint(nid(unit_id + ":copies"), "max", copies, scope="roster",
                                                             child=True, forces=True))
        self.add_abilities(node, ds, spec)
        if not spec["single"]:
            self.shield_swaps(node, ds, spec)
        self.link_weapon_rules(node)
        for key in ("selectionEntries", "selectionEntryGroups", "modifiers", "infoLinks", "profiles"):
            if key in node and not node[key]:
                del node[key]
        return node

    def shield_swaps(self, node, ds, spec):
        """A weapon that replaces the unit's shield (inv "-"): the shield's invulnerable-save ability hides once a
        model takes it; with `same`, every model takes the same weapon (Ancient Saurus' Sunstone great-axes)."""
        unit_id = node["id"]

        def carrying(option):  # the Alpha's pick and each model type's fixed weapon
            return [e["id"] for e in walk(node.get("selectionEntries", []) + node.get("selectionEntryGroups", []))
                    if isinstance(e, dict) and e.get("type") == "upgrade" and e.get("name") == option_name(option)]

        removing = [i for o, v in spec["inv"].items() if v == "-" for i in carrying(o)]
        if removing:
            shields = {self.resolve(ds, g)[1] for g in spec["unit_gear"]}
            for p in node.get("profiles", []):
                text = next((c.get("$text", "") for c in p.get("characteristics", [])), "")
                if p.get("typeName") == "Abilities" and p["name"] in shields and "invulnerable save" in text:
                    p["modifiers"] = [dict(type="set", field="hidden", value=True, conditions=[],
                                           conditionGroups=[dict(type="or", conditions=[
                                               selected(i, scope=unit_id) for i in removing])])]
        if spec.get("same"):
            groups = [carrying(o) for o in spec["same"]]
            assert all(groups), (ds["name"], spec["same"])
            names = " or ".join(option_name(o) for o in spec["same"])
            node.setdefault("modifiers", []).append(dict(
                type="add", field="error", value=f"All models in this unit must have the same weapon: {names}.",
                conditionGroups=[dict(type="and", conditionGroups=[
                    dict(type="or", conditions=[selected(i, scope=unit_id) for i in ids]) for ids in groups])]))

    def squad(self, node, ds, spec):
        unit_id = node["id"]
        unit_cat, _ = self.category(f"Count: {ds['name']} - models", hidden=True)
        family_cats = {}
        for m in spec["models"]:
            family_cats[m["name"]] = self.family(node, ds, spec, m, unit_cat)
        # sizes and prices from the datasheet's points
        sizes = [p["models"] for p in ds["points"]]
        prices = [p["points"] for p in ds["points"]]
        if sizes == [None]:  # one fixed size
            sizes = [sum(m["count"][1] for m in spec["models"] if not spec["by"] or m["name"] in spec["by"])]
        size_cat = unit_cat
        if spec["by"]:
            size_cat = family_cats[spec["by"][0]]
        node["costs"] = [dict(name="pts", typeId=POINTS, value=prices[0])]
        for i in range(1, len(sizes)):
            node["modifiers"].append(dict(field=POINTS, type="increment", value=prices[i] - prices[i - 1],
                                          conditions=[selected(size_cat, scope=unit_id, value=sizes[i])]))
        if len(sizes) > 1:
            what = spec["by"][0] if spec["by"] else "models"
            legal = ", ".join(str(s) for s in sizes[:-1]) + f" or {sizes[-1]}"
            node["modifiers"].append(dict(type="add", field="error", value=f"This unit has {legal} {what}.",
                                          conditionGroups=[dict(type="and", conditions=[
                                              selected(size_cat, scope=unit_id, kind="notEqualTo", value=s)
                                              for s in sizes])]))
        if spec["ratio"]:
            a, b, n = spec["ratio"]
            groups = []
            low, high = next(m["count"] for m in spec["models"] if m["name"] == b)
            for k in range(low, high + 1):
                groups.append(dict(type="and", conditions=[
                    selected(family_cats[b], scope=unit_id, kind="equalTo", value=k),
                    selected(family_cats[a], scope=unit_id, kind="notEqualTo", value=n * k)]))
            node["modifiers"].append(dict(type="add", field="error", value=f"This unit has {n} {a}s for each {b}.",
                                          conditionGroups=[dict(type="or", conditionGroups=groups)]))
        for item, bearer in spec["unit_options"]:
            # one model carries it for the unit: tick it, then pick the model (as the Skaven optional wargear)
            gear = self.gear_entry(unit_id + ":unit-option", item, ds)
            bearers = [i for (uid, name), ids in self.model_ids.items() if uid == unit_id and bearer in (None, name)
                       for i in ids]
            assert bearers, (ds["name"], item, bearer)
            gear["associations"] = [dict(
                name=gear["name"], id=nid(gear["id"] + ":bearer"), childId="model", includeChildSelections=True,
                min=1, max=1, scope=unit_id, defaultSelectionEntryId="none", label="Carried by",
                conditionGroups=[dict(type="or", conditions=[
                    dict(childId=b_, field="selections", scope="self", type="instanceOf", value=1, shared=True,
                         includeChildSelections=True) for b_ in bearers])])]
            gear["sortIndex"] = 50
            node["selectionEntries"].append(gear)
        for c in spec["unit_choices"]:  # picked for the whole unit (Ward-device)
            group = self.choice_group(unit_id, c, ds)
            group["sortIndex"] = 50
            node["selectionEntryGroups"].append(group)

    def family(self, node, ds, spec, m, unit_cat):
        """A model type: a single Alpha with its own picks, or counted models plus model types with other weapons."""
        unit_id = node["id"]
        low, high = m["count"]
        prof = next((p for p in ds["profiles"] if p["name"] == m["profile"]), ds["profiles"][0])
        cat_id, _ = self.category(f"Count: {ds['name']} - {m['name']}", hidden=True)
        links = [dict(name="count", id=nid(unit_id + m["name"] + ":unit-cat"), targetId=unit_cat, primary=False,
                      hidden=False)]

        def counted(e):
            e.setdefault("categoryLinks", []).extend([
                dict(name="count", id=nid(e["id"] + ":cat:" + cat_id), targetId=cat_id, primary=False, hidden=False),
                dict(name="count", id=nid(e["id"] + ":cat:" + unit_cat), targetId=unit_cat, primary=False,
                     hidden=False)])
            return e

        if (low, high) == (1, 1):
            mid = nid(unit_id + ":model:" + m["name"])
            model = counted(self.model_entry(mid, m["name"], ds, prof, m["fixed"], m["choices"], spec))
            model["constraints"] = [constraint(nid(mid + ":min"), "min", 1), constraint(nid(mid + ":max"), "max", 1)]
            model["sortIndex"] = 0
            node["selectionEntries"].append(model)
            self.model_ids[(unit_id, m["name"])] = [mid]
            return cat_id
        assert not m["choices"], m["name"]

        def model(mid, mname, items):
            inv = next((spec["inv"][i] for i in items if i in spec["inv"]), None)
            gear = [self.gear_entry(mid, item, ds, fixed=True) for item in items]
            return counted(entry(mid, mname, "model", selectionEntries=gear,
                                 profiles=[self.unit_profile(nid(mid + ":profile"), mname, prof, inv=inv)]))

        bid = nid(unit_id + ":model:" + m["name"])
        base = model(bid, m["name"], m["fixed"])
        mins, maxs = constraint(nid(bid + ":min"), "min", low), constraint(nid(bid + ":max"), "max", high)
        base["constraints"] = [mins, maxs]
        base["defaultAmount"] = low
        variants, errors, keys = [], [], OrderedDict()
        for v in m["variants"]:
            vid = nid(unit_id + ":variant:" + v["name"])
            ve = model(vid, v["name"], v["fixed"])
            limit = 0 if v["per"] else (v["count"] if v["count"] is not None else high)
            ve["constraints"] = [constraint(nid(vid + ":max"), "max", limit)]
            if v["per"]:  # only what the current unit size allows is offered
                ve["modifiers"] = [dict(field=ve["constraints"][0]["id"], type="increment", value=v["count"],
                                        repeats=[dict(childId=unit_cat, field="selections", scope=unit_id,
                                                      shared=True, includeChildSelections=True, value=v["per"],
                                                      repeats=1, roundUp=False)])]
            variants.append(ve)
            if v["count"] is not None:
                keys.setdefault(v["key"], dict(per=v["per"], count=v["count"], ids=[], names=[]))
                keys[v["key"]]["ids"].append(vid)
                keys[v["key"]]["names"].append(v["name"].split(" with ")[-1])
            for limit_id in ((mins["id"], maxs["id"]) if low != high else (maxs["id"],)):
                base.setdefault("modifiers", []).append(dict(field=limit_id, type="increment", value=-1, repeats=[
                    dict(childId=vid, field="selections", scope=unit_id, shared=True, includeChildSelections=True,
                         value=1, repeats=1, roundUp=False)]))
        for key, lim in keys.items():
            if len(lim["ids"]) < 2:
                continue  # a single model type's own limit already covers it
            kcat, _ = self.category(f"Count: {ds['name']} - {key}", hidden=True)
            for ve in variants:
                if ve["id"] in lim["ids"]:
                    ve["categoryLinks"].append(dict(name="count", id=nid(ve["id"] + ":cat:" + kcat), targetId=kcat,
                                                    primary=False, hidden=False))
            label = " or ".join(lim["names"])
            if lim["per"]:
                conds = []
                for n in range(1, 41):
                    cap = lim["count"] * (n // lim["per"])
                    conds.append(dict(type="and", conditions=[
                        selected(unit_cat, scope=unit_id, kind="equalTo", value=n),
                        selected(kcat, scope=unit_id, value=cap + 1)]))
                errors.append(dict(type="add", field="error",
                                   value=f"At most {lim['count']} {label} for every {lim['per']} models.",
                                   conditionGroups=[dict(type="or", conditionGroups=conds)]))
            else:
                errors.append(dict(type="add", field="error", value=f"At most {lim['count']} {label}.",
                                   conditions=[selected(kcat, scope=unit_id, value=lim["count"] + 1)]))
        if low == high:
            mins["value"] = 0
        span = f"{low}-{high}" if low != high else str(high)
        plural = m["plural"] or (m["name"] if m["name"].endswith("s") else m["name"] + "s")
        gid = nid(unit_id + ":family:" + m["name"])
        node["selectionEntryGroups"].append(dict(
            name=f"{span} {plural}", id=gid, hidden=False, defaultSelectionEntryId=base["id"],
            selectionEntries=[base] + variants,
            constraints=[constraint(nid(gid + ":min"), "min", low), constraint(nid(gid + ":max"), "max", high)]))
        node["modifiers"].extend(errors)
        self.model_ids[(unit_id, m["name"])] = [base["id"]] + [v["id"] for v in variants]
        return cat_id

    # ------------------------------------------------------------ army rules
    def army_rules(self):
        text = (self.source / "army_rules.md").read_text()
        for name, lines in sections(text):
            if name is None:
                continue
            self.rule(name, "\n".join(lines).strip())

    # ------------------------------------------------------------ attachments
    def associations(self, units):
        by_name = {u["name"]: u for u in units}
        for unit in units:
            ds = self.data[unit["name"]]
            if not ds["leader"]:
                continue
            targets = ds["leader"]["units"]
            missing = [t for t in targets if t not in by_name]
            assert not missing, (unit["name"], missing)
            support = ds["leader"]["kind"] == "Support"
            name, label = ("Supporting", "Supported by") if support else ("Leading", "Leader")
            unit["associations"] = [dict(
                name=name, id=nid(unit["id"] + ":Leader"), action="group", childId="unit", childName="unit",
                includeChildSelections=True, label=label, max=1, min=0, scope="force",
                conditionGroups=[dict(type="or", conditions=[
                    dict(childId=by_name[t]["id"], field="selections", scope="self", type="instanceOf", value=1,
                         shared=True, includeChildSelections=True) for t in targets])])]

    # ------------------------------------------------------------ spawnings
    def spawnings(self, units):
        """Sacred units: at most 25% of the points limit (50% with Sacred Host). Blessed units: only with the
        Blessed Spawnings detachment, at most three."""
        sacred_cat, _ = self.category("Sacred")
        host = self.det_ids[SACRED_HOST]
        blessed_det = self.det_ids[BLESSED_DET]
        groups = []

        def over(limit, with_host):
            share = 0.5 if with_host else 0.25
            return [selected(host, scope="roster", kind="atLeast" if with_host else "lessThan", value=1),
                    dict(childId=sacred_cat, field=POINTS, scope="roster", type="greaterThan", value=int(limit * share),
                         shared=True, includeChildSelections=True, includeChildForces=True)]

        for with_host in (False, True):
            for size_id, limit in BATTLE_SIZES:  # the Battle Size's limit, unless it is overridden
                groups.append(dict(type="and", conditions=[
                    selected(size_id, scope="roster"),
                    selected(OVERRIDE_LIMIT, scope="roster", kind="lessThan", value=1)] + over(limit, with_host)))
            for limit in OVERRIDE_RANGE:  # an overridden points limit
                groups.append(dict(type="and", conditions=[
                    selected(POINTS_LIMIT, scope="roster", kind="equalTo", value=limit)] + over(limit, with_host)))
        message = ("Sacred units can be at most 25% of the army's points limit (250 / 500 / 750 points at Incursion / "
                   "Strike Force / Onslaught, or a quarter of an overridden limit), or 50% with the Sacred Host "
                   "detachment.")
        blessed_cat, _ = self.category("Blessed")
        for unit in units:
            kws = self.data[unit["name"]]["keywords"]
            if "Sacred" in kws:
                unit.setdefault("modifiers", []).append(dict(type="add", field="error", value=message,
                                                             conditionGroups=[dict(type="or", conditionGroups=groups)]))
            if "Blessed" in kws:
                when = [selected(blessed_det, scope="roster", kind="lessThan", value=1)]
                unit.setdefault("modifiers", []).extend([
                    dict(type="set", field="hidden", value=True, conditions=when),
                    dict(type="add", field="error", value="Blessed units are only available with the Blessed "
                                                          "Spawnings detachment.", conditions=when)])
        self.categories["blessed"]["constraints"] = [dict(
            constraint(nid("blessed:max"), "max", BLESSED_MAX, scope="roster", child=True, forces=True),
            message="Blessed Spawnings: up to three Blessed units.")]
        # Sacred and Blessed breeds take their original datasheet's slot: one shared limit per original
        by_name = {u["name"]: u for u in units}
        families = {}
        for breed, parent in SPAWNING_PARENT.items():
            families.setdefault(parent, []).append(breed)
        for parent, breeds in families.items():
            limit = 6 if "Battleline" in self.data[parent]["keywords"] else 3
            cat_id, _ = self.category(f"Datasheet slot: {parent}", hidden=True)
            names = [parent] + breeds
            shown = ", ".join(names[:-1]) + " and " + names[-1]
            self.categories[f"datasheet slot: {parent}".casefold()]["constraints"] = [dict(
                constraint(nid("slot:" + parent), "max", limit, scope="roster", child=True, forces=True),
                message=f"{shown} share one datasheet slot: at most {limit} between them.")]
            for name in names:
                self.slot_cats[name] = cat_id
                unit = by_name[name]
                unit["categoryLinks"].append(dict(name=f"Datasheet slot: {parent}", id=nid(unit["id"] + ":slot"),
                                                  targetId=cat_id, primary=False, hidden=False))
                own = next(c for c in unit["constraints"] if c["id"] == nid(unit["id"] + ":copies"))
                own["value"] = limit  # a breed counts as its original, so it can fill the original's slots

    def repeat_costs(self, units):
        """Points steps: from the given copy on, a copy costs more (as the Covenant and Skaven catalogues). Copies are
        counted in the army in the order they were added; a Sacred or Blessed breed counts its whole datasheet slot."""
        for unit in units:
            step = REPEAT_COST.get(unit["name"])
            if not step:
                continue
            amount, copy = step
            counted = self.slot_cats.get(unit["name"], unit["id"])
            group = dict(field="selections", includeChildForces=True, includeChildSelections=True, repeats=1,
                         scope="parent", type="atLeast", value=copy - 1, conditions=[
                             dict(childId="any", field="selections", scope="self", type="before", value=1, shared=True,
                                  includeChildSelections=True),
                             dict(childId=counted, field="selections", scope="self", type="instanceOf", value=1,
                                  shared=True, includeChildSelections=True)])
            unit.setdefault("modifiers", []).append(dict(field=POINTS, type="increment", value=amount, conditionGroups=[
                dict(type="and", localConditionGroups=[group])]))

    # ------------------------------------------------------------ design pool
    def great_designs(self):
        """The ten Great Designs: [(rule name "N. Name", base effect, Empowered effect)]."""
        text = (self.source / "army_rules.md").read_text()
        body = dict((n, "\n".join(lines)) for n, lines in sections(text) if n)["The Great Designs"]
        return [(f"{m.group(1)}. {m.group(2)}", m.group(3), m.group(4)) for m in
                re.finditer(r"^■ \*\*(\d+)\. (.+?):\*\* (.+?) \*\*Empowered:\*\* (.+)$", body, flags=re.M)]

    def design_pool(self):
        """The Designs the army can draw: the ten Great Designs, plus those its detachments add (each shown only
        while its detachment is taken)."""
        links = []
        # Blessed Spawnings: the god picked as Patron shows its Design at the top of the pool, marked as the Patron
        patron_group = nid(self.det_ids[BLESSED_DET] + ":patron")
        great = self.great_designs()
        for p in PATRONS:
            design = p.split(" (", 1)[1].rstrip(")")
            name, base, empowered = next(g for g in great if g[0].split(". ", 1)[1].startswith(design))
            rule = self.rule(f"Patron Design: {name}", (
                "_Your Patron Design (Blessed Spawnings). It's always Foreseen to you, Celestial Discord can't move it, "
                f"and while it's revealed every unit from your army uses its Empowered effect._\n\n{base}\n\n"
                f"**Empowered:** {empowered}"))
            links.append(dict(id=nid("design-pool:patron:" + p), name=rule["name"], targetId=rule["id"], type="rule",
                              hidden=True, modifiers=[dict(field="hidden", value=False, type="set", conditions=[
                                  selected(nid(patron_group + ":" + p))])]))
        for name, base, empowered in great:
            rule = self.rule(name, f"{base}\n\n**Empowered:** {empowered}")
            links.append(dict(id=nid("design-pool:" + name), name=name, targetId=rule["id"], type="rule",
                              hidden=False))
        assert len(links) == 10 + len(PATRONS), len(links)
        for det in self.dets:
            for d in det["designs"]:
                name = f"{d['name']} ({det['name']})"
                text = f"_Added by {det['name']}._\n\n{d['text']}" + (
                    f"\n\n**Empowered:** {d['empowered']}" if d["empowered"] else "")
                rule = self.rule(name, text)
                links.append(dict(id=nid("design-pool:" + name), name=name, targetId=rule["id"], type="rule",
                                  hidden=True, modifiers=[dict(field="hidden", value=False, type="set", conditions=[
                                      selected(self.det_ids[det["name"]])])]))
        return reference_entry(nid("design-pool"), "Design Pool", links)

    # ------------------------------------------------------------ detachments
    def eligible(self, enh, ds):
        kws = set(ds["keywords"])
        character = "Character" in kws
        if "Epic Hero" in kws:
            return False
        if enh["upgrade"] == character:  # Enhancements go on characters, Upgrades on other units
            return False
        spec = ENH_ELIGIBLE.get(enh["name"])
        if spec is None:
            words = re.sub(r"^any ", "", enh["restriction"])
            words = re.sub(r"\b(unit|model|models|CHARACTER|CHARACTERS)\b", "", words)
            words = re.sub(r",?\s*excluding\s*$", "", words).strip()
            spec = dict(all=[w.capitalize() if w != "SERAPHON" else "Seraphon" for w in words.split()])
        if spec.get("names"):
            return ds["name"] in spec["names"]
        have = kws | {"Seraphon"}
        return (all(k in have for k in spec.get("all", []))
                and (not spec.get("any") or bool(kws & set(spec["any"])))
                and not kws & set(spec.get("none", [])))

    def detachments(self, units):
        did = nid("detachment-entry")
        gid = nid("detachment-group")
        group = dict(name="Detachment", id=gid, hidden=False, selectionEntries=[],
                     constraints=[constraint(nid(gid + ":min"), "min", 1, field=DP, child=True),
                                  constraint(nid(gid + ":max"), "max", 2, field=DP, child=True)], modifiers=[])
        group["import"] = True
        det_entry = entry(did, "Detachment", categoryLinks=[dict(name="Configuration", id=nid(did + ":cat"),
                                                                 primary=True, targetId=CONFIGURATION)],
                          constraints=[dict(id=nid(did + ":min"), field="selections", includeChildForces=True,
                                            includeChildSelections=True, scope="roster", shared=True, type="min",
                                            value=1),
                                       dict(id=nid(did + ":max"), field="selections", includeChildForces=True,
                                            includeChildSelections=True, scope="roster", shared=True, type="max",
                                            value=-1)],
                          selectionEntryGroups=[group])
        enhancements, strat_links = [], []
        for det in self.dets:
            det_id = self.det_ids[det["name"]]
            node = entry(det_id, det["name"], constraints=[constraint(nid(det_id + ":max"), "max", 1)],
                         costs=[dict(name="Detachment Points", typeId=DP, value=det["dp"])], rules=[],
                         categoryLinks=[])
            tags = (["3DP Detachment"] if det["dp"] == 3 else []) + det["disposition"]
            node["categoryLinks"] = [self.cat_link(det_id, t) for t in tags]
            if det["tag"]:  # Unique: CITY - one city detachment per army (as Skaven's Unique: CLAN)
                node["categoryLinks"].append(self.cat_link(det_id, "Unique: " + det["tag"]))
            body = []
            for r in det["rules"]:
                body.append(f"**{r['name']}:** {r['text']}" if r["name"] else r["text"])
            intro = f"_{det['focus']}_\n\n" if det["focus"] else ""
            node["rules"].append(dict(name=det["rule_name"], id=nid(det_id + ":rule"), hidden=False,
                                      description="\n\n" + intro + "\n\n".join(body)))
            for d in det["designs"]:
                text = d["text"] + (f"\n\n**Empowered:** {d['empowered']}" if d["empowered"] else "")
                node["rules"].append(dict(name=f"Design: {d['name']}", id=nid(det_id + ":design:" + d["name"]),
                                          hidden=False, description="\n\n_Added to the Plan pool._\n\n" + text))
            if det["name"] == BLESSED_DET:  # the Patron, picked when you muster your army
                pid = nid(det_id + ":patron")
                designs = [name for name, _, _ in self.great_designs()]

                def patron(p):  # each god shows its Design, so the pick says what the Patron Design does
                    design = p.split(" (", 1)[1].rstrip(")")
                    rule_name = next(n for n in designs if n.split(". ", 1)[1].startswith(design))
                    return entry(nid(pid + ":" + p), p, constraints=[constraint(nid(pid + ":" + p + ":max"), "max", 1)],
                                 infoLinks=[dict(id=nid(pid + ":" + p + ":design"), name=rule_name,
                                                 targetId=nid("rule:" + rule_name), type="rule", hidden=False)])
                node["selectionEntryGroups"] = [dict(
                    name="Patron", id=pid, hidden=False, selectionEntries=[patron(p) for p in PATRONS],
                    constraints=[constraint(nid(pid + ":min"), "min", 1), constraint(nid(pid + ":max"), "max", 1)])]
            group["selectionEntries"].append(node)
            for e in det["enhancements"]:
                enhancements.append(self.enhancement(det, det_id, e, units))
            for s in det["stratagems"]:
                name = f"{det['name']} — {s['name']} / {s['cp']} CP"
                fields = [("When", s["when"]), ("Target", s["target"]), ("Effect", s["effect"])]
                body = f"*{s['type']} Stratagem*\n\n" + "\n\n".join(f"### {k}\n\n{v}" for k, v in fields)
                rule = self.rule(name, body)
                strat_links.append(dict(name=name, id=nid("stratagem-references:" + rule["id"]), targetId=rule["id"],
                                        type="rule", hidden=True, modifiers=[
                                            dict(field="hidden", value=False, type="set",
                                                 conditions=[selected(det_id)])]))
        # Only one detachment with the same Unique tag: the others can't be picked once one is taken
        for tag in sorted({d["tag"] for d in self.dets if d["tag"]}):
            ucat = self.categories[("unique: " + tag).casefold()]
            ucat["constraints"] = [dict(constraint(nid(ucat["id"] + ":max"), "max", 1, scope="roster", child=True),
                                        message=f"Only one Unique: {tag} detachment can be taken.")]
            tagged = [n for n in group["selectionEntries"] if any(d["name"] == n["name"] and d["tag"] == tag
                                                                   for d in self.dets)]
            for node in tagged:
                others = [selected(o["id"], scope="roster") for o in tagged if o is not node]
                node["modifiers"] = [dict(type="set", field=node["constraints"][0]["id"], value=0,
                                          conditionGroups=[dict(type="or", conditions=others)])]
        return det_entry, enhancements, strat_links

    def enhancement(self, det, det_id, e, units):
        eid = nid("enhancement:" + det["name"] + ":" + e["name"])
        name = e["name"] + (" [Upgrade]" if e["upgrade"] else "")
        description = f"{'Upgrade: ' if e['upgrade'] else ''}{e['restriction']}.\n\n{e['text']}"
        shared = e["upgrade"]  # 11e: up to three of the same Upgrade, sharing one Enhancement selection
        node = entry(eid, name, costs=[dict(name="pts", typeId=POINTS, value=e["points"]),
                                       dict(name="Enhancements", typeId=ENHANCEMENT_SLOT, value=1),
                                       dict(name="Enhancement or Upgrade", typeId=self.enh_count, value=1)],
                     constraints=[constraint(nid(eid + ":max"), "max", 3 if shared else 1, scope="roster",
                                             child=True)],
                     rules=[dict(name=e["name"], id=nid(eid + ":rule"), hidden=False, description=description)])
        if shared:
            node["modifiers"] = [dict(field=ENHANCEMENT_SLOT, type="set", value=0, conditionGroups=[dict(
                type="and", localConditionGroups=[dict(
                    field="selections", includeChildSelections=True, repeats=1, scope="roster", type="atLeast",
                    value=1, conditions=[
                        dict(childId="any", field="selections", scope="self", type="before", value=1, shared=True,
                             includeChildSelections=True),
                        dict(childId=eid, field="selections", scope="self", type="instanceOf", value=1, shared=True,
                             includeChildSelections=True)])])])]
        hits = 0
        for unit in units:
            ds = self.data[unit["name"]]
            if not self.eligible(e, ds):
                continue
            groups = unit.setdefault("selectionEntryGroups", [])
            g = next((x for x in groups if x["name"] == "Enhancements and Upgrades"), None)
            if not g:
                gid = nid(unit["id"] + ":enhancements")
                g = dict(name="Enhancements and Upgrades", id=gid, hidden=False, entryLinks=[],
                         constraints=[constraint(nid(gid + ":max"), "max", 1)])
                groups.append(g)
            link = dict(name=name, id=nid(g["id"] + ":" + eid), targetId=eid, type="selectionEntry", hidden=True,
                        modifiers=[dict(field="hidden", value=False, type="set", conditions=[selected(det_id)])],
                        constraints=[constraint(nid(g["id"] + ":" + eid + ":once"), "max", 1)])
            link["import"] = True
            g["entryLinks"].append(link)
            hits += 1
        if not hits:
            self.log.append(f"No eligible unit for {name}")
        node["_eligible"] = hits
        return node


def reference_entry(eid, name, links):
    node = entry(eid, name, categoryLinks=[dict(name="Reference", id=nid(eid + ":cat"), targetId=REFERENCE,
                                                primary=True, hidden=False)],
                 constraints=[constraint(nid(eid + ":min"), "min", 1), constraint(nid(eid + ":max"), "max", 1)])
    node["infoLinks"] = links
    return node


def strip_private(node):
    for sub in walk(node):
        if isinstance(sub, dict):
            for key in [k for k in sub if k.startswith("_")]:
                del sub[key]


def build(source, system_path):
    system = json.loads(Path(system_path).read_text())
    b = Builder(source, system)
    b.army_rules()
    b.read_lores()
    missing = [n for n in b.data if n not in UNITS] + [n for n in UNITS if n not in b.data]
    assert not missing, missing
    units = [b.datasheet(n) for n in b.data]
    b.associations(units)
    b.spawnings(units)
    b.repeat_costs(units)
    det_entry, enhancements, strat_links = b.detachments(units)
    apply_effects(b, units, enhancements)
    third = next(e["id"] for e in enhancements if e["name"] == THIRD_GENERATION)
    for unit in units:
        ds = b.data[unit["name"]]
        if not (ds.get("lores") or {}).get("choice") or not any(
                isinstance(n, dict) and n.get("targetId") == third for n in walk(unit)):
            continue
        group = next(g for g in unit["selectionEntryGroups"] if g["name"] == "Lore")
        group["modifiers"] = [dict(field=c["id"], type="set", value=2, conditions=[selected(third, scope=unit["id"])])
                              for c in group["constraints"]]  # Third Generation: a second lore, picked in the same box
    for unit in units:  # an Attached Unit has at most one Enhancement or Upgrade
        unit.setdefault("constraints", []).append(dict(
            id=nid(unit["id"] + ":attached-enhancement"), childId="any", field=b.enh_count, type="max", value=1,
            scope="root-entry", shared=True, includeChildSelections=True, includeChildForces=False,
            traverseAssociationGroup=True, message="An attached unit can only take 1 Enhancement or Upgrade."))
    warlord_role = next(c for c in b.system["categoryEntries"] if c["name"] == "Warlord")
    warlord_id = nid("warlord-selection")
    warlord = entry(warlord_id, "Warlord", categoryLinks=[dict(name="Warlord", id=nid(warlord_id + ":cat"),
                                                               targetId=warlord_role["id"], primary=False,
                                                               hidden=False)],
                    constraints=[constraint(nid(warlord_id + ":max"), "max", 1, scope="roster", child=True)])
    for unit in units:
        if "Character" in b.data[unit["name"]]["keywords"]:
            unit.setdefault("entryLinks", []).append(dict(name="Warlord", id=nid(unit["id"] + ":warlord"),
                                                          targetId=warlord_id, type="selectionEntry", hidden=False,
                                                          **{"import": True}))
    army_ref_id = nid("army-rules-and-references")
    army_ref = reference_entry(army_ref_id, "Army Rules and References",
                               [dict(id=nid(army_ref_id + ":" + n), name=n, targetId=b.rules[n]["id"], type="rule",
                                     hidden=False) for n in ARMY_RULES])
    strat_ref = reference_entry(nid("stratagem-references"), "Stratagem References", strat_links)
    design_ref = b.design_pool()

    cat = OrderedDict()
    cat["name"] = NAME
    cat["id"] = nid("catalogue")
    cat["battleScribeVersion"] = 2.03
    cat["gameSystemId"] = "sys-352e-adc2-7639-d610"
    cat["xmlns"] = "http://www.battlescribe.net/schema/catalogueSchema"
    cat["library"] = False
    cat["type"] = "catalogue"
    cat["revision"] = REVISION
    cat["gameSystemRevision"] = b.system["revision"]
    cat["authorName"] = "Xverse homebrew"
    cat["authorContact"] = ""
    cat["readme"] = ("Seraphon 11th-edition homebrew (Seraphon for 40K 11e — Homebrew Rules, Dec 1 2026). Points are "
                     "the document's playtest estimates.")
    cat["costTypes"] = [dict(name="Enhancement or Upgrade", id=b.enh_count, defaultCostLimit=-1, hidden=True)]
    cat["profileTypes"] = [SPELLS_TYPE]
    cat["categoryEntries"] = list(b.categories.values())
    shared = [det_entry, army_ref, design_ref, strat_ref, warlord] + units + enhancements
    cat["sharedSelectionEntries"] = shared
    cat["entryLinks"] = [dict(name=e["name"], id=nid("root:" + e["id"]), hidden=False, targetId=e["id"],
                              type="selectionEntry", **{"import": True}) for e in [det_entry, army_ref, design_ref, strat_ref] + units]
    cat["sharedRules"] = list(b.rules.values())
    strip_private(cat)
    detachment_point_counter(cat)
    format_subrules(cat)
    for msg in b.log:
        print("NOTE:", msg)
    return dict(catalogue=cat), b


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True)
    parser.add_argument("--system", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    data, _ = build(args.source, args.system)
    Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("Wrote", args.output)


if __name__ == "__main__":
    main()
