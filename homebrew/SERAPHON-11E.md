# Seraphon 11th-edition homebrew catalogue

**Xenos - Seraphon (Homebrew)**, revision 12, built from "Seraphon for 40K 11e — Homebrew Rules" (Dec 1, 2026).
The rules document itself is not kept in this repository.

## Files

| File | What it is |
|---|---|
| `seraphon-tools/extract.py` | Turns the document's text (`pdftotext -layout`) into the source files below |
| `seraphon-source/datasheets.json` | 75 datasheets: statlines, weapons, psychic abilities, abilities, wargear, Leader/Support, keywords, points |
| `seraphon-source/detachments.json` | 23 detachments: DP, Force Dispositions, rules, Designs, enhancements/upgrades, stratagems |
| `seraphon-source/army_rules.md` | The Great Plan, Astromancy, the Great Designs, the Geomantic Web, Reptilian Construct, Celestial Sorcery, the three lores, Spawnings, species abilities |
| `seraphon_units.py` | How each datasheet's wargear options become New Recruit models and choices |
| `seraphon_build.py` | Builds `Xenos - Seraphon (Homebrew).json` |
| `seraphon_validate.py` | Checks the catalogue against the source (weapons, statlines, abilities, points, keywords, enhancements, stratagems) |

Rebuild and check:

```
python3 homebrew/seraphon_build.py --source homebrew/seraphon-source --system 'Warhammer 40,000.json' \
    --output 'Xenos - Seraphon (Homebrew).json'
python3 homebrew/seraphon_validate.py            # --verbose lists every enhancement's eligible units
```

## How the document's rules are shown in New Recruit

- **Unit sizes** are the sizes the document prices (Saurus Warriors 10 or 20, Kroxigor 3 or 6); other sizes show an
  error. Alphas are picked like characters; special weapons are model types with their "for every N models" limits.
- **Hunting Packs** are 1 or 3 beasts, with an error unless there are 2 Skink Handlers for each.
- **Spells** (revision 11) are in a Spells box on each PSYKER, as in the Skaven catalogue: its datasheet spells
  ("Name (Psychic Level N)") and the three spells of each lore it knows. Psyker levels are abilities ("Psyker Level N").
- **Lores** (revision 11): the Lore of the Heavens and the Lore of Beasts, three spells each, in the Skaven format
  (WHEN / TARGET / EFFECT, damage as spell hits), with an EMPOWERED effect while the PSYKER is Attuned in place of the
  Skaven Overcast. Lord Mazdamundi and the Skink Starseer know the Lore of the Heavens, the Skink Oracle on Troglodon
  the Lore of Beasts; the Slann Mage-Priest and Skink Priest pick one (free). The Slann's six other lores and the lore
  weapons are gone (the Slann keeps its Starbolt), and the
  Skink Priest's Sky-Fire Hex and Primal Vigour are replaced by the full lores. Celestial Sorcery now covers using
  spells, Empowered spells, spell hits and psychic weapons.
- **Lore of Life** (revision 12), as in Total War: Warhammer III, where Slann can take Life but Skink Priests can't:
  Regrowth (Psychic Level 1: heal up to 3 wounds on one model or return 1 destroyed model; Empowered: return up to 2
  models of 3 Wounds or less), Flesh to Stone (Psychic Level 1: +1 Toughness against an attacking enemy unit;
  Empowered: also worsen the attacks' AP by 1) and The Dwellers Below (Psychic Level 2: 8 spell hits S5 AP-1 D1
  [IGNORES COVER]; Empowered: -2" Move and no Advancing until your next turn). Only the Slann Mage-Priest can pick it;
  the Skink Priest still picks Heavens or Beasts. **Third Generation** now lets the Slann pick a second lore in the same
  Lore box (it shows an error until the second is picked), so it can know any two of the three.
- **Star-buckler** sets the model's invulnerable save to 4+ when taken; a Sunstone great-axe removes the Ancient
  Saurus model's jade-shield save. Ley anchor and Ley-engine give the unit GEOMANTIC.
- **Sacred Spawnings** are their own datasheets (SACRED keyword). Sacred units over 25% of the points limit
  (250 / 500 / 750) show an error on each Sacred unit; Sacred Host raises it to 50%. Since revision 5 an overridden
  points limit (Battle Size > Override points limit?) is used instead of the Battle Size's when it is set.
- **Datasheet slots** (revision 2): a Sacred or Blessed breed takes its original datasheet's slot, so the original and
  its breeds share one limit (Ancient Saurus and Temple Guard: 3 between them; Kroxigor, Sacred Kroxigor and Blessed
  Kroxigor: 3; Saurus Warriors, Albino Saurus and Blessed Saurus Warriors: 6, as Saurus Warriors are Battleline).
- **Battleline breeds** (revision 3): Albino Saurus and Red Crested Skinks have BATTLELINE, as their originals (Saurus
  Warriors, Skink Cohort) do; the document said Sacred units never have it. Blessed units still don't.
- **Points steps** (revision 4), as the Covenant and Skaven catalogues: from a given copy of a datasheet on, that copy
  costs more (`REPEAT_COST` in `seraphon_units.py`). About 10% of the smallest unit's price, rounded to 5: Characters
  +5 (up to 60 pts), +10 (up to 150) or +20, from the 3rd copy; Battleline +5 / +10 / +15 from the 4th copy; other
  units +5 to +30 from the 3rd copy; TITANIC units, and other MONSTER and VEHICLE units of 200+ points, +25 / +30 /
  +50 from the 2nd copy (revision 5: Brontadon, Ancient Stegadon and Tortugon Bastiladon moved there); Epic Heroes none. A Sacred or
  Blessed breed counts the units already in its datasheet slot (a Temple Guard after two Ancient Saurus is a 3rd copy).
- **Ordered Cohort** (revision 4): Saurus Warriors and Blessed Saurus Warriors get +1 Attack on clubs and spears while
  the unit has 5 or more models (was 10).
- **Design Pool** (revision 7): a reference entry with the Designs the army can draw: the ten Great Designs, plus each
  taken detachment's Designs (a detachment's Designs show only while it is taken).
- **Optional wargear** (revision 7): stardrake icons, war-drums, signal horns, serpent idols, ancient icons and blot toads
  are ticked on the unit, then the model that carries them is picked, as the Skaven optional wargear. Where the rules
  name the model type ("1 Saurus Warrior can be equipped with..."), only that type can carry it; "1 model" lets any
  model carry it.
- **Jaws** (revision 7): Powerful jaws on Saurus Warriors, Albino Saurus and Blessed Saurus Warriors, and Terradon jaws
  on Terradon Riders, are S5 (were S4), as on every other jaws profile.
- **Epic Hero weapons** (revision 9): Gor-Rok's Mace of Ulumak and Oxyotl's Golden Blowpipe of P'Toohee are Damage 3
  (were D3); Gor-Rok's Powerful jaws are A2 (were A1), twice a Saurus's, as Nakai's Crushing jaws are twice a
  Kroxigor's.
- **Ripperdactyl beak and claws** (revision 10): Damage 3 (was D3) on the Skink Chief on Ripperdactyl and the
  Ripperdactyl Riders. No weapon has a plain D3 Damage any more.
- **Blessed Spawnings** datasheets are hidden unless the Blessed Spawnings detachment is taken, which also asks for
  the Patron; more than three Blessed units is an error.
- **Detachments** list their rule, their Designs ("Added to the Plan pool") and their stratagems (in Stratagem
  References while the detachment is taken). CITY detachments are **Unique: CITY** (revision 6): only one can be
  taken, as Skaven's Unique: CLAN; picking another city detachment replaces the first.
- **Enhancements** go on non-Epic-Hero characters with the printed keywords; **Upgrades** go on non-character units.
- **Effects on the datasheet** (revision 8, `EFFECTS_ENH` and `EFFECTS_DET` in `seraphon_units.py`, as the Skaven
  catalogue's stat effects): while an Enhancement or Upgrade is taken, or a detachment is in the army, the datasheets
  show its unconditional changes: characteristics (W, T, OC, M, invulnerable saves), weapon profiles (A, S, AP, D,
  Range, keywords), keywords (GEOMANTIC, ASTROMANCER, TRANSPORT) and abilities (Stealth, Infiltrators, Scouts 6",
  Deep Strike, Feel No Pain), and Last Defenders hides MONSTER CHARACTERS' Damaged abilities. Effects from several
  sources stack (Sunclaw and Itza on a Saurus Oldblood's jaws: A3 AP-1). Effects with a condition ("while...", "in a
  turn in which...", "once per battle") stay in the rules text.

## Notes on the document

- Coalesced Host and Starborne Host have 5 Enhancements/Upgrades each; the design notes say 3–4 for 2 and 3 DP
  detachments. Both are built as printed.
- Comet of Casandora (Lord Kroak) and Comet of Cassandora (Lord Mazdamundi, Hexoatl) are spelled differently; both are
  kept as printed.
- All points are the document's playtest estimates ("Estimated N points").
