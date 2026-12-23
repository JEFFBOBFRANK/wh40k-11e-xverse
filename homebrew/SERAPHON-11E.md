# Seraphon 11th-edition homebrew catalogue

**Xenos - Seraphon (Homebrew)**, revision 21, built from "Seraphon for 40K 11e — Homebrew Rules" (Dec 1, 2026).
The rules document itself is not kept in this repository.

## Files

| File | What it is |
|---|---|
| `seraphon-tools/extract.py` | Turns the document's text (`pdftotext -layout`) into the source files below |
| `seraphon-source/datasheets.json` | 79 datasheets (75 from the document, 4 added): statlines, weapons, psychic abilities, abilities, wargear, Leader/Support, keywords, points |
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
  (WHEN / TARGET / EFFECT, damage as spell hits). Lord Mazdamundi and the Skink Starseer know the Lore of the Heavens,
  the Skink Oracle on Troglodon the Lore of Beasts; the Slann Mage-Priest and Skink Priest pick one (free). The Slann's
  six other lores and the lore weapons are gone (the Slann keeps its Starbolt), and the Skink Priest's Sky-Fire Hex
  and Primal Vigour are replaced by the full lores. Celestial Sorcery now covers using spells, spell hits and psychic
  weapons.
- **Lore of Life** (revision 12), as in Total War: Warhammer III, where Slann can take Life but Skink Priests can't:
  Regrowth (Psychic Level 1: heal up to 3 wounds on one model or return 1 destroyed model), Flesh to Stone (Psychic
  Level 1: +1 Toughness against an attacking enemy unit) and The Dwellers Below (Psychic Level 2: 8 spell hits S5 AP-1
  D1 [IGNORES COVER]). Only the Slann Mage-Priest can pick it; the Skink Priest still picks Heavens or Beasts.
  **Third Generation** now lets the Slann pick a second lore in the same Lore box (it shows an error until the second
  is picked), so it can know any two of the three.
- **No Empowered spells** (revision 13): spells have no EMPOWERED effect (revisions 11 and 12 gave each lore spell one
  while its PSYKER was Attuned, in place of the Skaven Overcast). The Great Designs keep their own Empowered effects.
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
- **Weapon options** (revision 14), so each choice is a real trade-off and the tiers match 11e Space Marines
  (trooper, sergeant, Support, Leader):
  - Sunstone great-axe A3 (was 2): it now out-hits the Ancient celestite blade, which keeps the jade shield.
  - Moonstone glaive A5 on the Saurus Scar-Veteran and A6 on the Albino Scar-Veteran (were 4 and 5); Sunstone lance
    A4 on the Scar-Veteran on Cold One (was 3); Moon-hammer A5 on the Kroxigor Poolwarden (was 4). These two-handed
    weapons now out-hit the one-handed weapon that can take a star-buckler.
  - Saurus Sunblood: Sunstone war-mace A6 (was 5), Leader-level like a Captain; Celestite warblade AP-3 (was -2), the
    armour-piercing pick against the mace's Strength.
  - Saurus Alpha and Blessed Alpha: Sunstone maul A3 (was 2) and Celestite warblade A4 (was 3), as a Marine Sergeant's
    power fist and power weapon. Albino Alpha's Moonstone warblade A3 WS3+ (was A4 WS2+), a sergeant, not a Captain.
  - The Sunbolt gauntlet is gone from Saurus Warriors, Albino Saurus and Blessed Saurus Warriors; characters keep it.
  - No random Attacks: D3 is 2, D6 is 4, 2D6 and D6+3 are 7, D3+3 is 5, D6+6 is 10 (Starbolt, Azyrite force barrier,
    Sunbolt gauntlet, Sunflare, Sunburst caster and mortar, Sunleech bolas, Venom gaze, Lesser starbolt, and the
    Primeval Noxious spittle, Solar engine beam, Spike volley, Rampart sunfire batteries and Starlight bolt).
  - The Slann's lore option names the Lore of Life.
- **Weapon selector** (revision 14): weapons show plain names, as in the other armies ("Celestite warblade", not
  "Celestite warblade (Alpha)"; "Moonstone glaive", not "(two-handed)"); the model says who carries it. The Alphas'
  picks are "Melee weapon" or "Ranged weapon" boxes instead of "Alpha weapon". Where an Alpha's weapon has its own
  profile (Temple halberd, Sotek war-maul), both rows share the name, as a Marine Sergeant's does. Sotek's Bite says
  "Coilmaster only" in its text instead of its name. Entry ids are unchanged, so saved lists keep their picks.
- **New datasheets** (revision 15), not in the document:
  - **Blessed Tetaxi on Ma'toq** (Epic Hero, 200 pts): the Prophet of Tepok on an enormous Terradon. M14" T7 Sv4+ W10,
    4+ invulnerable save (Stone of Tehemundi). Psyker Level 3 with the Lore of the Heavens and Revelation of Tepok
    (Psychic Level 2: reveal an Unrevealed Design and use its base effect within 12" until your next Command phase).
    Prophet of Tepok: +2 to Readings, the next Design is Foreseen each round, once per battle swap two Unrevealed
    Designs. Shared Visions (Aura): Skink units within 9" have Ignores Cover and can target Hidden units.
  - **Pliodons**, void-swimming reptiles that work only with Skinks (Monster, Primeval, Fly, Deep Strike, Spawn-Kin
    (Skinks)): **Pliodon** (150 pts, combat; Void Ambush sets it up more than 6" from enemies when it Deep Strikes),
    **Pliodon Void-Ferry** (140 pts; transports 15 Skink Infantry, Firing Deck 15; Void Dive once per battle) and
    **Ancient Pliodon** (260 pts; transports 10 Skink Infantry, Firing Deck 10; Old Beyond Reckoning, Death Roll, and
    Void Leviathan: Skink units within 6" have a 5+ invulnerable save). Points steps: +15 from the 3rd Pliodon or
    Void-Ferry, +25 from the 2nd Ancient Pliodon.
- **Great Designs** (revision 16): Wrath of the Ancients' Empowered effect is +2 Attacks only (no -1 Damage); The Great
  Spawning's Empowered effect returns up to D3 models (was 3); Comet's Fall picks up to 3 enemy units within 6" of the
  point, hits on a 3+ (was 2+) for D3 mortal wounds or D3+3 against a MONSTER or VEHICLE (was D6), with no 6-wound
  cap.
- **Playtest changes** (revision 17):
  - Kroxigor carry Skinks without a detachment: every KROXIGOR datasheet (Kroxigor, Sacred, Blessed and Ancient Kroxigor,
    the Poolwarden and Nakai) has TRANSPORT, and its Spawn-Kin (Skinks) is now a transport capacity and Firing Deck of
    5 per KROXIGOR model (8 per ANCIENT KROXIGOR model). The old Kroxigor Spawn-Kin effect (+1 WS and battle-shock
    re-rolls near Skinks) moved into Spawn-Kin Cohort. The Skinks' Spawn-Kin and the Pliodons' are unchanged.
  - Spawn-Kin Cohort's rule (Riding the Brutes): Skinks firing from a Kroxigor or Pliodon's Firing Deck get +1
    Strength, and a Kroxigor unit with Skinks embarked gets +1 WS and battle-shock re-rolls.
  - Celestial Discord: on an unmodified 1, your opponent picks one Unrevealed Design on the Path without looking and
    swaps it with a random Unwritten Design, which becomes Foreseen to them.
  - Cold One Riders' Celestite war-spear is S7 (was S6); their 5+ invulnerable save is unchanged.
- **Living Fortresses names** (revision 18): no "herd" wording. The rule is Walking Bastions (was The Herd), with
  Interlocking Bastions (was Herd Instinct); the Design is Shelter of the Bastions; the Stratagems are Brace the Bastion
  and Shield the Faithful; the enhancement is Temple Warbell (was Herd-Leader's Bell). Rules text is unchanged. A list
  that had Herd-Leader's Bell needs Temple Warbell picked again.
- **Blessed Spawnings Patron** (revision 19): your Patron Design is always Foreseen to you, wherever it is (on the
  Path or among the Unwritten Designs). In New Recruit, each god in the Patron pick shows its Great Design.
- **Revision 20:** the Design Pool shows your Patron Design first, as "Patron Design: ...", with the Patron rules, only
  for the god you picked. [PISTOL] is now the 11e [CLOSE-QUARTERS] (Gaze of Kroak, Sunbolt gauntlets, Boltspitters,
  Venom dart, Sunstalker precursor), and Crew javelins lose it (Assault only).
- **Revision 21:** Ripperdactyl Riders' beak and claws are S6 (was S5), as on the Skink Chief on Ripperdactyl.
- **Revision 22:** Anchored (Geomantic Web) is +1 Strength to Attuned units' melee weapons only; its melee
  Hit re-rolls are gone. Rampaging units re-roll melee Hit rolls of 1 instead of getting +1 Attacks.
- **Revision 23:** the Ancient Carnosaur's Swallow Whole can't pick CHARACTER models. It now succeeds on a 4+, the
  same odds it had against non-characters (5+ with the old +1).
- **Revision 24:** Pool-Blessed [Upgrade] returns non-CHARACTER models only, so it can't bring back a Leader.
- **Revision 25:** Pool-Blessed [Upgrade] can't be taken by KROXIGOR units (Sacred Kroxigor).
- **Revision 26:** the three Pliodons no longer have Spawn-Kin (Skinks).
- **Revision 27:** Pool-Blessed [Upgrade] returns destroyed non-CHARACTER models with a combined Wounds characteristic
  of 6 or less instead of D3 models, so it's worth about the same on any unit; Sacred Kroxigor can take it again.
- **Revision 28:** Oldblood on Carnosaur has the SAURUS keyword (its rider is a Saurus, as Kroq-Gar on Grymloq), so
  SAURUS rules such as Jaws of the Sun, The Sunclaw Rises and SAURUS CHARACTER Enhancements apply to it (not Ancient
  Discipline, which needs Unyielding Cohort).
- **Revision 29:** Lord Kroak's invulnerable save is 4+ (was 3+).
- **Revision 30:** Blade of Realities (Sunclaw Temple-Host) and Ancestral Maul (Defenders of the Great Plan) add 1 to
  the Damage of one melee weapon the bearer selects when the army is mustered, not all of its melee weapons. The
  datasheet no longer shows +1 Damage on every weapon; the Enhancement's text says which.
- **Revision 31:** Terradon Riders' Sunstone Bombardment deals its D3 mortal wounds on each 3+ (was 2+).
- **Revision 32:** every KROXIGOR datasheet (Kroxigor, Sacred, Blessed and Ancient Kroxigor, the Poolwarden and
  Nakai) has M8". Spawn-Kin (Skinks) is its original rule again (+1 Weapon Skill and battle-shock re-rolls within 6"
  of non-MONSTER SKINK units), and the transport capacity and Firing Deck are a separate ability, Skink Bearers.
- **Revision 33:** Skink Bearers no longer says that embarked units make an emergency disembark when the unit is
  destroyed (the core transport rules cover it).
- **Revision 34:**
  - Spawn-Kin Cohort's Riding the Brutes: a KROXIGOR unit with SKINK models embarked counts as being within 6" of a
    non-MONSTER SKINK unit for Spawn-Kin (Skinks), and when it ends a Charge move it rolls one D6 per embarked SKINK
    model (up to 6) against one enemy unit in Engagement Range: each 5+ is 1 mortal wound. Skinks firing from a
    Kroxigor or Pliodon's Firing Deck still get +1 Strength.
  - Spell hits are gone: Seraphon damage spells inflict mortal wounds. Urannon's Thunderbolt rolls six D6 (1 mortal
    wound per 4+); The Amber Spear deals D3 mortal wounds, or D3+3 to a MONSTER or VEHICLE; The Dwellers Below rolls
    one D6 per model in the target (up to 8) and deals 1 mortal wound per 3+. Celestial Sorcery no longer has the
    Spell Hits rule.
- **Revision 35:**
  - Rules that return destroyed models now return only non-CHARACTER models: the Temple-Ship's Starlight Healing,
    Mazdamundi's Apotheosis, the Cosmic Engine (Engine of the Gods and Tehenhauin), the Bastiladon's Revivification
    Crystal, Regrowth, and Starborne Host's Starfall Conjuration and Starlight Reforging.
  - The 15 datasheet spells use the WHEN / TARGET / EFFECT layout of the lore spells, so they follow Celestial Sorcery:
    the spell resolves whatever the psychic roll, and an unmodified 1 battle-shocks the PSYKER's unit afterwards (the
    old text said a 1 cancelled the spell). Effects are unchanged, except that Venom Hex is used just after the Skink
    Oracle shoots in your Shooting phase and targets a unit its Noxious spittle hit that phase (it was used at the start
    of the phase, before the spittle could hit anything).
- **Revision 36:** Ancient Saurus with Sunstone great-axes lose their Jade shields in the catalogue: the Jade shields
  ability is hidden once any model has a great-axe (their statlines already showed no invulnerable save). The swap is
  "All models", so a unit with both great-axes and Ancient celestite blades shows an error. The other shields (Jade
  shields on Saurus Warriors, Cold One Riders, Albino Saurus and Blessed Saurus Warriors; Celestite shields on Skink
  Cohorts, Blessed Skink Cohorts, Ripperdactyl Riders and Raptadon Chargers) can't be swapped away and are unchanged;
  every Star-buckler sets its bearer's invulnerable save to 4+.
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
