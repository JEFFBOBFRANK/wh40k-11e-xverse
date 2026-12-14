# Xverse — Warhammer 40,000 11e homebrew

This fork includes Skaven, Black-Flag, Covenant, Seraphon and a playtest Agents of the Imperium v0.9.2 catalogue.

## Install in New Recruit

1. Open **Games → Add more games → Add from Github**.
2. Choose **Latest Commit (Head)**.
3. Enter `https://github.com/JEFFBOBFRANK/wh40k-11e-xverse` and add the game.
4. Create a list using **Imperium - Agents of the Imperium** and **Army Roster**.
5. Select Battle Size, Detachments and one Force Disposition. Add native units or Requisitions as permitted by the selected detachments.

Detachment profiles show their rules. Force Disposition is selected in Configuration. **Requisition Options → Include Legends** turns Legends datasheets on or off (off by default). Requisition units are grouped by faction. The seven Assassinorum operatives are Epic Heroes, limited to one of each and excluded from Enhancements. **Unique: ORDO** permits only one Ordo Detachment in the army. Stratagems are in the separate **Stratagem References** selection and follow the selected detachments. Army references use separate readable rule sections.

If this fork is already installed, update it to **Latest Commit (Head)** and update the list's data. Catalogue and system revisions have been increased for these fixes. Existing official Agents lists may need rebuilding because the native roster has changed.

**Only the homebrew armies are offered.** The 34 official army catalogues are marked as libraries, so a new list offers only Emperor's Children, Skaven, Agents of the Imperium, Covenant and Seraphon. Their files are still in the repository and still load, so catalogues that import them keep working. Each catalogue changes only on its `library` and `revision` lines. To offer the official armies again, run `python3 homebrew/hide_official.py --undo` (run it without `--undo` to hide them again).

## Agents build status

58 native datasheets; 23 household retainers; 17 detachments; 46 Enhancements/Upgrades. Parent datasheets are included for Requisitions.

**Playtest build:** structural/source checks passed, but live roster and card-export testing is pending. Five unit model counts are provisional. Read [validation notes](homebrew/VALIDATION.md) before use. This catalogue replaces the Agents root roster, including its behavior when imported by other Imperial catalogues.

Skaven and Black-Flag catalogue files are preserved. No automatic upstream updates are enabled.

## Sources

- Original data: https://github.com/BSData/wh40k-11e
- Authoring tutorial: https://github.com/DerTanteKethe/custom40k-homebrew-system/wiki/NewRecruit-Data-Author-Tutorial
- Agents rules: the user's complete homebrew codex v0.9.2, transcribed in `homebrew/source-data.json`.

Unofficial fan content; not endorsed by Games Workshop or New Recruit. Parent publications remain authoritative for requisitioned datasheets and points. A rebuild script and validation script are provided in `homebrew/`.

## Emperor’s Children v3.1

The custom EC catalogue now includes all 58 datasheets (45 EC and 13 Legions of Excess allies), 15 detachments, 40 enhancements/upgrades, 60 stratagems, equipment and permanent elixir choices from the 7 November 2026 codex. Refresh to Latest Commit (Head), then create a new **Chaos - Emperor's Children** Army Roster.

Legions of Excess appear only with Carnival of Excess, Perfumed Procession or Ritual Host, with a validated points allowance. See [EC validation and source gaps](homebrew/ec-VALIDATION.md): ten new packages lack printed dispositions, so their standard disposition choices are provisional. The source transcription, deterministic builder and checks are in `homebrew/ec-*`.


## Skaven 11th edition

The **Chaos - Skaven** catalogue is rebuilt from the Skaven 11th-edition homebrew codex: 58 datasheets (including the four Verminlord datasheets), 12 detachments, enhancements, Workshop Projects and stratagems, laid out like the Emperor's Children catalogue. Refresh to Latest Commit (Head) and update your list data. Lists that used the old single Verminlord need that unit added again. See [Skaven notes](homebrew/SKAVEN-11E.md).

## Covenant 11th edition

The **Xenos - Covenant (Homebrew)** catalogue is built from Codex: Covenant v5.5.0 with the revised Caste Hierarchy and per-unit shield regeneration: 65 datasheets, Sergeant and Auxiliary models added inside units, 18 detachments, enhancements, upgrades and stratagems, laid out like the Emperor's Children catalogue. Unofficial fan content; Halo is the property of Microsoft and Halo Studios. See [Covenant notes](homebrew/COVENANT-11E.md).

## Seraphon 11th edition

The **Xenos - Seraphon (Homebrew)** catalogue is built from "Seraphon for 40K 11e — Homebrew Rules" (Dec 1, 2026), plus Blessed Tetaxi and three Pliodons: 79 datasheets, 23 detachments (including the seven Unique: CITY detachments, one per army) with their Designs, enhancements, upgrades and stratagems, and the Great Plan, Geomantic Web, Reptilian Construct and Celestial Sorcery army rules. Sacred units are limited to 25% of the points limit (50% with Sacred Host); Blessed units appear only with Blessed Spawnings. All points are the document's playtest estimates. See [Seraphon notes](homebrew/SERAPHON-11E.md).

## Faction icons

Emperor’s Children and Agents of the Imperium use their standard faction names so New Recruit displays the built-in emblems. Their homebrew versions remain EC v3.1 and Agents v0.9.2, recorded in the catalogue notes. Catalogue identifiers and all rules/selections are preserved.

The repository has no `settings/icons.json`: a custom icon map pointing to images missing from the repository removed New Recruit's built-in icons for every faction.

The Covenant icon is `icons/armies/xenos-covenant-homebrew.png` and the Seraphon icon is `icons/armies/xenos-seraphon-homebrew.png`. New Recruit reads faction images from a data repository's `icons/armies/` folder and matches the file name to the catalogue name (lowercase, punctuation and spaces as dashes), so it adds that one icon without replacing the built-in ones. To use a different image, replace that file (PNG or SVG) with the same name.

## EC datasheets and references

EC keeps the standard Unit, Ranged Weapons and Melee Weapons profiles and its existing equipment/model choices. Bespoke rules now use separately named Abilities profiles, matching the structure used by Agents, Space Marines and Chaos Space Marines. Core abilities and weapon keywords link to the existing system rules. All 58 datasheets have the custom codex publication and starting page recorded.

Army Rules and References retains twenty source sections, with mobile-readable labelled rows for mustering, commanders, psyker levels, summoning outcomes, transport capacities, Leader/Support attachments, signature elixirs and the back-page reminder. The eight Warband Elixirs retain separate timing, duration and amplified-effect paragraphs. The original full datasheet transcription is retained as a hidden rule for source auditing. No points, stats, equipment choices, attachments, elixir selections or validation limits changed in this display pass.



## Datasheet display cleanup — EC and Agents

Both homebrew catalogues now keep actual datasheet abilities separate from shared rules. Composition/equipment and duplicate printed keyword summaries are retained in unit configuration notes, with original profiles hidden for auditing. Core rules use standard rule references with their printed values (including Scouts, Feel No Pain, Deadly Demise, Firing Deck and Damaged). Leader/Support eligibility, psychic levels, Supreme Commander and genuine equipment restrictions remain visible. Agents retainers receive the same core/faction cleanup. Points, weapon/stat profiles, native keyword tags, equipment groups, attachments, Legends options, Ordo restrictions, Requisition budgets and EC ally allowances are unchanged. Update to Latest Commit (Head) and update your list data.

The shared formatter is `homebrew/datasheet_format.py`; both builders call it. Regression results are in `homebrew/datasheet-validation-results.json`.
