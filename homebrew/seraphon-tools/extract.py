"""Seraphon homebrew PDF text -> structured source files.

The input is the PDF's text from `pdftotext -layout`, with the "Page N of 122" footers removed (the PDF itself is
not kept in the repository). Writes datasheets.json and detachments.json; army_rules.md is written by hand.

Usage: python3 extract.py clean.txt ../seraphon-source
"""
import json
import re
import sys
from pathlib import Path

LORES = ["Heavens", "Light", "Life", "Beasts", "Fire", "Metal", "Shadows", "Death"]
ROW = re.compile(r'^\s*(?P<name>\S.*?)\s+(?P<range>Melee|\d+")\s+(?P<A>\S+)\s+(?P<BS>\S+)\s+(?P<S>\S+)\s+'
                 r'(?P<AP>-?\d+)\s+(?P<D>\S+)(?:\s+(?P<kw>\S.*))?$')
STAT_HEAD = re.compile(r'^\s*(Model\s+)?M\s+T\s+SV\s+W\s+LD\s+OC(\s+INVSV)?\s*$')
ITEM = re.compile(r"^(?P<name>[A-Z0-9][^:]{0,90}?):\s+(?P<rest>\S.*)$")
SECTION = re.compile(r"^(Ranged weapons|Melee weapons|Psychic Abilities(?: \(.+\))?|Abilities|Wargear options|Wargear abilities|"
                     r"Lores|Ward-device \(pick one\))\s*$")
LIST_HEADS = ("Core abilities:", "Army rules:", "Leader:", "Support:")
ROLE_ORDER = ["Epic Hero", "Character", "Battleline", "Vehicle", "Monster", "Mounted", "Beast", "Infantry"]


def squash(text):
    return re.sub(r"\s+", " ", text).strip()


def keywords_list(text):
    text = squash(text)
    if text in ("—", "-", ""):
        return []
    parts = [p.strip() for p in re.split(r",\s*", text) if p.strip()]
    return parts


def join_kw(a, b):
    a, b = a.rstrip(), b.strip()
    if not a:
        return b
    return a + b if a.endswith("-") else a + " " + b


def split_items(lines, keep_sub=True):
    """(indent, text) lines -> [(name, text)] using 'Name: text' starts after a sentence end."""
    items = []
    base = None
    prev_end = True
    for indent, text in lines:
        m = ITEM.match(text)
        starts = m and (prev_end or text.startswith(LIST_HEADS)) and ". " not in m.group("name") and \
            len(m.group("name").split()) <= 12
        if starts and base is not None and indent >= base + 3 and keep_sub:
            items[-1][1].append("\n■ " + text)  # a sub-item (Realmshaper Engine, Sun-Heart powers)
        elif starts:
            base = indent if base is None or not items else min(base, indent) if indent < base else base
            name, rest = m.group("name"), m.group("rest")
            if name == "Damaged":  # "Damaged: 1–5 wounds remaining: While ..."
                head, rest = rest.split(": ", 1)
                name = f"Damaged: {head}"
            items.append([name, [rest]])
            if base is None:
                base = indent
        elif items:
            items[-1][1].append(text)
        prev_end = text.rstrip().endswith((".", ":")) or text.startswith(("Core abilities:", "Army rules:"))
    out = []
    for name, parts in items:
        body = ""
        for p in parts:
            if p.startswith("\n■ "):
                body = body.rstrip() + p
            else:
                body = join_text(body, p)
        out.append((name.strip(), squash_keep_bullets(body)))
    return out


def join_text(a, b):
    """Join wrapped lines; a word broken at a hyphen ("battle-" / "shock") is joined without a space."""
    if not a or a.endswith("\n"):
        return a + b
    if re.search(r"[A-Za-z]-$", a):
        return a + b
    return a + " " + b


def squash_keep_bullets(text):
    return "\n".join(squash(part) for part in text.split("\n"))


def parse_weapons(lines):
    """Weapon table lines (header excluded) -> list of weapon dicts. Wrapped names/keywords are joined."""
    out = []
    for raw in lines:
        if not raw.strip() or re.match(r"^\s*Weapon\s+Range\s+A\s+(BS|WS)", raw):
            continue
        m = ROW.match(raw)
        if m and not (out and len(raw) - len(raw.lstrip()) > 40):
            kw = (m.group("kw") or "").strip()
            out.append(dict(name=squash(m.group("name")), range=m.group("range"), A=m.group("A"), BS_WS=m.group("BS"),
                            S=m.group("S"), AP=m.group("AP"), D=m.group("D"), _kw=kw))
            continue
        if not out:
            raise ValueError("weapon continuation without row: " + raw)
        indent = len(raw) - len(raw.lstrip())
        chunks = re.split(r"\s{2,}", raw.strip())
        last = out[-1]
        if indent > 40:  # keywords only
            last["_kw"] = join_kw(last["_kw"], raw.strip())
        else:
            last["name"] = squash(last["name"] + " " + chunks[0])
            if len(chunks) > 1:
                last["_kw"] = join_kw(last["_kw"], " ".join(chunks[1:]))
    for w in out:
        w["keywords"] = keywords_list(w.pop("_kw"))
        w["BS_WS"] = "N/A" if w["BS_WS"] in ("N/A", "-") else w["BS_WS"]
    return out


def parse_points(text):
    text = squash(text)
    m = re.search(r"Estimated (.+?points[^.]*?(?:\([^)]*\))?(?:\s*/\s*\d+ points \([^)]*\))?)[.;]", text)
    if not m:
        return None
    sizes = re.findall(r"(\d+) points(?: \((\d+) [^)]*\))?", m.group(1))
    return [dict(models=int(n) if n else None, points=int(p)) for p, n in sizes]


def parse_datasheet(block):
    lines = block.split("\n")
    title = lines[0][len("Datasheet: "):].strip()
    i = 1
    if title.count("(") > title.count(")"):
        title += " " + lines[1].strip()
        i = 2
    spawning = None
    name = title
    m = re.match(r"^(.*?) \((.+)\)$", title)
    if m:
        name, spawning = m.group(1), m.group(2)
        if spawning == "Battleline":
            spawning = None
        elif name == spawning:  # Sacred Kroxigor (Sacred Kroxigor)
            spawning = "Sacred Kroxigor"
    # flavour and points: everything before the stat header
    head = []
    while i < len(lines) and not STAT_HEAD.match(lines[i]):
        head.append(lines[i])
        i += 1
    head_text = squash(" ".join(head))
    points = parse_points(head_text)
    flavour = head_text.split(" Estimated ")[0].strip()
    lore = None
    if "Lore:" in head_text:
        flavour, lore = head_text.split("Lore:", 1)
        flavour = flavour.split(" Estimated ")[0].strip()
        lore = lore.strip()
    # stat lines
    header = lines[i]
    multi = header.strip().startswith("Model")
    i += 1
    profiles = []
    while i < len(lines):
        raw = lines[i]
        if not raw.strip():
            i += 1
            if profiles:
                nxt = next((l for l in lines[i:] if l.strip()), "")
                if not (multi and re.match(r"^\s*[A-Z][\w' ]+?\s+\d+\"", nxt)):
                    break
            continue
        cells = re.split(r"\s{2,}|\s(?=\d+\")", raw.strip()) if multi else raw.split()
        if multi:
            mm = re.match(r'^\s*(.+?)\s+(\d+"\S*)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)(?:\s+(\S+))?\s*$', raw)
            if not mm:
                break
            pname, vals = mm.group(1), [mm.group(k) for k in range(2, 9)]
        else:
            if not re.match(r'^\s*\d+"', raw):
                break
            pname, vals = name, cells
        keys = ["M", "T", "SV", "W", "LD", "OC", "INV"]
        prof = dict(name=pname, **{k: (v if v not in (None, "—", "-") else "-") for k, v in zip(keys, vals + [None] * 7)})
        profiles.append(prof)
        i += 1
    # sections
    sections = []
    current = ["_pre", []]
    tail = dict(composition="", keywords="", transport="")
    mode = None
    for raw in lines[i:]:
        s = raw.strip()
        if s.startswith("Faction keyword:"):
            break
        if s.startswith("Unit composition:"):
            mode = "composition"
            tail[mode] = s[len("Unit composition:"):].strip()
            continue
        if s.startswith("Keywords:"):
            mode = "keywords"
            tail[mode] = s[len("Keywords:"):].strip()
            continue
        if s.startswith("Transport:") and not s.startswith("Transport: This unit has a transport"):
            mode = "transport"
            tail[mode] = s[len("Transport:"):].strip()
            continue
        if mode and s:
            tail[mode] = join_text(tail[mode], s)
            continue
        if mode and not s:
            continue
        if SECTION.match(s):
            sections.append(current)
            current = [s, []]
            continue
        current[1].append(raw)
    sections.append(current)
    ds = dict(name=name, spawning=spawning, flavour=flavour, lore=lore, points=points, profiles=profiles,
              ranged_weapons=[], melee_weapons=[], psychic=[], psychic_note=None, core=[], army_rules=[],
              abilities=[], leader=None, wargear_options=[], wargear=[], lores=[], ward_devices=[],
              composition=squash(tail["composition"]), transport=squash(tail["transport"]))
    kw = squash(tail["keywords"])
    note = None
    if ". " in kw:
        kw, note = kw.split(". ", 1)
    ds["keywords"] = [k.strip() for k in kw.split(",") if k.strip()]
    ds["keyword_note"] = note
    for sec, body in sections:
        rows = [(len(l) - len(l.lstrip()), l.strip()) for l in body if l.strip()]
        if sec == "Ranged weapons":
            ds["ranged_weapons"] = parse_weapons(body)
        elif sec == "Melee weapons":
            ds["melee_weapons"] = parse_weapons(body)
        elif sec.startswith("Psychic Abilities"):
            note = re.match(r"Psychic Abilities\s*(?:\((.+)\))?", sec).group(1)
            ds["psychic_note"] = note
            for nm, text in split_items(rows, keep_sub=False):
                pm = re.match(r"^(?:(\w+) – )?(.+?) \(psychic level (\d)\)$", nm)
                assert pm, (name, nm)
                ds["psychic"].append(dict(lore=pm.group(1), name=pm.group(2), level=int(pm.group(3)), text=text))
        elif sec in ("Abilities", "_pre"):
            table = [l for l in body if re.match(r"^\s*(Result\s+Effect|\d+\+ )", l) or (l.startswith(" " * 20) and
                                                                                       l.strip())]
            ability_lines = rows
            if any(re.match(r"^\s*Result\s+Effect", l) for l in body):
                start = next(k for k, l in enumerate(body) if re.match(r"^\s*Result\s+Effect", l))
                ability_lines = [(len(l) - len(l.lstrip()), l.strip()) for l in body[:start] if l.strip()]
                ds["_table"] = parse_table(body[start:])
            for nm, text in split_items(ability_lines):
                add_ability(ds, nm, text)
        elif sec == "Wargear options":
            ds["wargear_options"] = [t for t in sentences(rows)]
        elif sec == "Wargear abilities":
            ds["wargear"] = [dict(name=n, text=t) for n, t in split_items(rows)]
        elif sec == "Ward-device (pick one)":
            ds["ward_devices"] = [dict(name=n, text=t) for n, t in split_items(rows)]
        elif sec == "Lores":
            ds["lores"] = parse_lores(body)
    if "_table" in ds:
        table = ds.pop("_table")
        target = next(a for a in ds["abilities"] if a["name"] == "Cosmic Engine")
        target["text"] += "\n" + "\n".join(f"■ {r}: {e}" for r, e in table)
    ds["role"] = next(r for r in ROLE_ORDER if r in ds["keywords"])
    return ds


def parse_table(lines):
    rows = []
    for raw in lines:
        s = raw.strip()
        if not s or re.match(r"^Result\s+Effect$", s):
            continue
        m = re.match(r"^(\d+\+ .+?)\s{2,}(.*)$", s)
        if m:
            rows.append([m.group(1), m.group(2)])
        else:
            rows[-1][1] = join_text(rows[-1][1], s)
    return [(r, squash(e)) for r, e in rows]


def sentences(rows):
    out = []
    for _, text in rows:
        if out and not out[-1].endswith("."):
            out[-1] = join_text(out[-1], text)
        else:
            out.append(text)
    return [squash(o) for o in out]


def add_ability(ds, name, text):
    if name == "Core abilities":
        ds["core"] = [c.strip() for c in text.split(",") if c.strip()]
    elif name == "Army rules":
        ds["army_rules"] = [c.strip() for c in text.split(",") if c.strip()]
    elif name in ("Leader", "Support"):
        m = re.match(r"This model can lead the following units: (.+)\.$", text)
        assert m, (ds["name"], text)
        ds["leader"] = dict(kind=name, units=[u.strip() for u in re.split(r",\s*", m.group(1))])
    else:
        ds["abilities"].append(dict(name=name, text=text))


def parse_lores(body):
    lores, abilities = [], []
    rows = [l for l in body if l.strip()]
    for raw in rows:
        s = raw.strip()
        lm = re.match(r"^(%s)\s+(.+?)\s+(\d+\")\s+(\S+)\s+(\S+)\s+(\S+)\s+(-?\d+)\s+(\S+)\s+(.+)$" % "|".join(LORES), s)
        if lm:
            lores.append(dict(lore=lm.group(1), weapon=dict(name=lm.group(2).strip(), range=lm.group(3), A=lm.group(4),
                                                             BS_WS=lm.group(5), S=lm.group(6), AP=lm.group(7),
                                                             D=lm.group(8), keywords=keywords_list(lm.group(9)))))
    ab_rows = [(len(l) - len(l.lstrip()), l.strip()) for l in rows
               if not re.match(r"^\s*(Lore\s+Weapon|%s)\s" % "|".join(LORES), l) and
               not l.strip().startswith(("Each lore ability", "psychic roll by", "the effect."))]
    for nm, text in split_items(ab_rows):
        m = re.match(r"^(.+?) \((\w+), (.+?) phase\)$", nm)
        assert m, nm
        lore = next(l for l in lores if l["lore"] == m.group(2))
        lore["ability"] = dict(name=m.group(1), phase=m.group(3), text=text)
    intro = " ".join(l.strip() for l in rows if l.strip().startswith(("Each lore ability", "psychic roll by",
                                                                       "the effect.")))
    return dict(intro=squash(intro), lores=lores)


# ------------------------------------------------------------------ detachments
DET_HEAD = re.compile(r"^(?P<dp>\d) DP · (?P<disp>[^·]+?)(?: · (?P<tag>CITY))?$")
ENH = re.compile(r"^(?P<name>.+?) \((?P<restr>.*?)(?:, )?(?P<pts>\d+) pts\): (?P<text>.+)$")
STRAT = re.compile(r"^(?P<name>.+?) \((?P<cp>\d)CP, (?P<type>[^)]+)\): (?P<text>WHEN: .+)$")


def det_items(lines):
    """Lines of a block -> items; an item starts with 'Name (' or 'Name:' after a sentence end."""
    items = []
    prev_end = True
    for raw in lines:
        s = raw.strip()
        if not s:
            continue
        item = ITEM.match(s)
        starts = prev_end and (re.match(r"^[A-Z][\w'’ -]+? \((?:\d|Upgrade|[A-Z]{3,}|any|Stegadon|\d+ pts)", s) or
                               (item and ". " not in item.group("name") and len(item.group("name").split()) <= 8))
        if starts and not s.startswith(("WHEN:", "TARGET:", "EFFECT:", "Empowered:")):
            items.append(s)
        elif items:
            items[-1] = join_text(items[-1], s)
        else:
            items.append(s)
        prev_end = s.endswith((".", ":"))
    return [squash(i) for i in items]


def parse_detachments(text):
    start = text.index("\nCoalesced Host\n3 DP")
    end = text.index("\nTechnology\n")
    lines = text[start:end].split("\n")
    dets = []
    k = 0
    while k < len(lines):
        if k + 1 < len(lines) and DET_HEAD.match(lines[k + 1].strip()) and lines[k].strip():
            title = lines[k].strip()
            m = DET_HEAD.match(lines[k + 1].strip())
            nm = re.match(r"^(.*?)(?: \((.+)\))?$", title)
            dets.append(dict(name=nm.group(1), focus=nm.group(2), dp=int(m.group("dp")),
                             disposition=[d.strip() for d in m.group("disp").split("/")], tag=m.group("tag"),
                             _lines=[]))
            k += 2
            continue
        if dets:
            dets[-1]["_lines"].append(lines[k])
        k += 1
    for d in dets:
        body = d.pop("_lines")
        blocks, cur = [], None
        for raw in body:
            s = raw.strip()
            if s.startswith("Detachment rule:"):
                cur = ["rule", s[len("Detachment rule:"):].strip(), []]
                blocks.append(cur)
            elif s.startswith(("Design added to the Plan pool", "Designs added to the Plan pool")):
                cur = ["designs", None, []]
                blocks.append(cur)
            elif re.match(r"^(Enhancements and Upgrades|Enhancements|Enhancement|Upgrades)(\s*\(.*\))?$", s):
                cur = ["enhancements", re.match(r".*?(?:\((.*)\))?$", s).group(1), []]
                blocks.append(cur)
            elif s == "Stratagems":
                cur = ["stratagems", None, []]
                blocks.append(cur)
            elif cur:
                cur[2].append(raw)
        d["rule_name"], d["rules"], d["designs"], d["enhancements"], d["stratagems"] = None, [], [], [], []
        for kind, label, lines_ in blocks:
            items = det_items(lines_)
            if kind == "rule":
                d["rule_name"] = label
                for it in items:
                    m = ITEM.match(it)
                    if m and len(m.group("name").split()) <= 8 and ". " not in m.group("name"):
                        d["rules"].append(dict(name=m.group("name"), text=m.group("rest")))
                    else:
                        d["rules"].append(dict(name=None, text=it))
            elif kind == "designs":
                for it in items:
                    m = ITEM.match(it)
                    base, _, emp = m.group("rest").partition(" Empowered: ")
                    d["designs"].append(dict(name=m.group("name"), text=base.strip(), empowered=emp.strip() or None))
            elif kind == "enhancements":
                for it in items:
                    m = ENH.match(it)
                    assert m, (d["name"], it)
                    restr = m.group("restr").strip().rstrip(",").strip() or label
                    upgrade = restr.startswith("Upgrade")
                    d["enhancements"].append(dict(name=m.group("name"), points=int(m.group("pts")), upgrade=upgrade,
                                                  restriction=re.sub(r"^Upgrade:\s*", "", restr), text=m.group("text")))
            elif kind == "stratagems":
                for it in items:
                    m = STRAT.match(it)
                    assert m, (d["name"], it)
                    body = m.group("text")
                    parts = re.split(r"\s*(WHEN|TARGET|EFFECT):\s*", body)
                    fields = dict(zip(parts[1::2], parts[2::2]))
                    d["stratagems"].append(dict(name=m.group("name"), cp=int(m.group("cp")), type=m.group("type"),
                                                when=fields["WHEN"], target=fields["TARGET"], effect=fields["EFFECT"]))
    return dets


def main():
    text = Path(sys.argv[1]).read_text().replace("\f", "")  # page breaks
    text = re.sub(r"\n\s*Page \d+ of \d+\s*\n", "\n", text)
    out = Path(sys.argv[2])
    ds_part = text[text.index("\nDatasheet: "):text.index("\nDetachments\nEach detachment")]
    blocks = ["Datasheet: " + b for b in re.split(r"\nDatasheet: ", ds_part)[1:]]
    sheets = [parse_datasheet(b) for b in blocks]
    dets = parse_detachments(text)
    (out / "datasheets.json").write_text(json.dumps(sheets, indent=1, ensure_ascii=False) + "\n")
    (out / "detachments.json").write_text(json.dumps(dets, indent=1, ensure_ascii=False) + "\n")
    print(len(sheets), "datasheets,", len(dets), "detachments")


if __name__ == "__main__":
    main()
