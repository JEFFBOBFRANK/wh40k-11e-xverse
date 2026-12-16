# Covenant 11th-edition homebrew

`Xenos - Covenant (Homebrew).json` is built from Codex: Covenant v5.5.0. Caste Hierarchy is the revised
version in `homebrew/covenant-source/army_rules.md`. Shielding Trait keeps SP on each model, but the Shield
Save is a 2+ InSv that costs SP (revision 109), and Regenerating Shields gives each unit D3 lost SP (D3+1 for
Vehicle and Mounted units) to split between its models, instead of D3 for every model. Everything else is as
printed in the codex. The layout follows the Emperor's Children and Skaven catalogues.

## What New Recruit shows

- 65 datasheets: 7 Epic Heroes, 10 Characters, 4 Battleline, 21 Infantry, 4 Mounted, 1 Monster,
  16 Vehicles and 2 Fortifications. The 6 Sergeant and 7 Auxiliary entries are models added inside units;
  they are not units of their own.
- **Squads** use real model counters. Weapon swaps are their own model types beside the plain model, as on
  the Emperor's Children Tormentors (e.g. "Unggoy Warrior with Needler"). Limits such as "for every 5
  models, 1 can..." scale with the unit size; model types that share one limit (Plasma Rifle or Needler)
  count together. Paid swaps add their points. New Recruit shows an error for an illegal unit size.
- **Sergeant**: an optional group listing the Sergeant entries the datasheet allows. Each Sergeant keeps
  its own loadout choices, and shows the Caste Doctrines it can issue in a "Caste Doctrines" table (revision 40).
- **Auxiliary**: one entry per species (revision 3): Sangheili, Jiralhanae, Yig-Yar, T'vaoan, Unggoy, Huragok
  and Yanme'e. The unit's group lists the species its datasheet allows (T'vaoan have the Yig-Yar keyword, so
  they appear wherever Yig-Yar do). The allowance is shown in "Auxiliary Slots": for example a Grunt Cadre
  gets 2 slots for every 5 Unggoy Warriors, a Sangheili or Jiralhanae model uses 2 and a Yig-Yar or T'vaoan
  model 1. Fixed allowances (Special Operations Team: 5 Sangheili) are flat.
- **Auxiliary options**: each Auxiliary has its weapon options (the old specialists' loadouts) and a
  "Specialist ability" group: one ability per model, at the points shown.

  | Auxiliary | Pts | Specialist abilities |
  |---|---|---|
  | Sangheili | 20 | Forward Operative +10, Vengeful Pursuit +10, Remote Destructive Device +10 |
  | Jiralhanae | 20 | Pack Enforcer free, Sworn Protector (with Personal Shield Generator, SP 3) +15, Stalking Predator (re-roll charge rolls; was Scouts 6" before revision 82) +10 |
  | Yig-Yar | 10 | Mark the Target +10, Spotter's Nest +15, Trailblazer +10 |
  | T'vaoan | 20 | Hunter's Pounce (charge after falling back; replaced Trailblazer in revision 82) +10, Break from the Pack +10 |
  | Unggoy | 15 | Ammunition Runner free, Forward Infiltration +10, Proximity Detonation +5 |
  | Huragok | 25 | Biological Restoration free, Shield Maintenance +5 |
  | Yanme'e | 5 (revision 80) | Targeting Relay free, Harrying Swarm (-1 to charge rolls against its unit) free (revision 80), Hive Engineer (at the end of every phase, one model in its unit regains 1 lost SP; revision 84, replaced Forward Swarm in revision 83) +5 |

  The Unggoy Auxiliary's ranged weapon is a Plasma Pistol, Plasma Rifle, Needler or Fuel Rod (+10); the Storm Rifle
  is no longer an option (revision 55).
  A Plasma Repeater costs +5pts on the Sangheili Ultra and on the Warrior Cadre's Sangheili Major (revision 56): it
  was a free, strictly better swap for the Storm Rifle. Other free Plasma Repeaters are unchanged.
  Proximity Detonation replaces all of the Unggoy's weapons with Unstable Plasma Charges: taking it empties the
  Weapons group, and New Recruit shows an error until the other weapon is removed. A Yig-Yar with a Covenant
  Carbine, Needle Rifle, Particle Beam Rifle or Stalker Rifle cannot take a Wrist Shield (New Recruit shows an
  error). The T'vaoan Auxiliary (revision 57) uses the same weapon slots as the others: Ranged weapon (2 Plasma
  Rifles, Plasma Rifle, Covenant Carbine and Plasma Rifle, Storm Rifle, Plasma Repeater, Brute Shot; 2 Needlers, Fuel
  Rod or Skewer +10), Sidearm (Plasma Pistol, Bolt Spiker, Spiker), Melee weapon (T'vaoan Plasma Sabres; Energy Sword,
  Heavy Plasma or Brute Heavy Melee Weapon, Twin-linked Energy Swords +10, only with 2 Plasma Rifles; Yig-Yar Plasma
  Sabre, only with a Storm Rifle and Plasma Pistol) and Wargear (Satchel Charge with a Brute Shot; Wrist Shield +5
  with a single Plasma Rifle). The codex's package pairings are New Recruit errors. Since revision 71, Twin-linked
  Energy Swords (+10) replace all of its weapons (they clear the Ranged weapon and Sidearm slots), as on the Sangheili
  Ultra and Auxiliary; the T'vaoan Skirmishers' Twin-Blade is Twin-linked Energy Swords alone too. Two small loosenings: a sidearm
  can be left off, and a Storm Rifle and Plasma Pistol can keep the T'vaoan Plasma Sabres.
- **Auxiliary table** (revision 40): an Auxiliary model's abilities, its Specialist ability and its keywords show
  in their own "Auxiliary" table on the unit, apart from the unit's Abilities (as the Shields table).
- **Shields**: a "Shields" table shows SP on the wargear that gives it (e.g. "Sangheili Personal Shield: 2",
  "Wrist Shield: 6") or on the model when no wargear does (vehicles).
- Wargear that gives an invulnerable save (Combat Shield, Layered Colony Armour) sets it on the stat line.
- **Stealth Projector** (revision 71): Lone Operative (12"). Sangheili Rangers, Swordmasters, Special Operations Team
  and Yig-Yar Marksmen carry one Stealth Projector for the unit (revision 60), and it gives every model in the unit
  Lone Operative, so the unit (and an attached unit it is part of) benefits. Thel 'Vadam's and the Headtaker's give
  Lone Operative to the bearer only, so Thel does not hide the unit he leads. A Sangheili Auxiliary's Stealth Projector
  (+5) gives every model in its unit Stealth only.
- Leaders attach with New Recruit's Leading links, from each datasheet's LEADER list. The Unggoy Deacon and San'Shyuum
  Advisor are SUPPORT characters (revision 59): they attach with a Supporting link, so a unit can have one Leader and
  one of them (e.g. a Grunt Cadre led by a Shipmaster and supported by a Deacon). The Sangheili Honor Guard and Jiralhanae
  Entourage are neither Leaders nor Supports (revision 54): their Honor Guard Retinue / Entourage ability joins them to a
  COVENANT CHARACTER unit, or the unit it leads, before the battle (one per unit). In New Recruit this is a "Retinue
  of" link to every Covenant character. The characters are model entries, so since revision 55 the link targets
  "model-or-unit", as the Necron Cryptothralls' Cryptek Retinue does; the revision 54 "unit" link offered nothing.
  Living Bulwark (Honor Guard, revision 56): while a CHARACTER is part of the unit, attacks allocated to any model in
  it have AP worsened by 1. The CHARACTER's +1 Sv is gone. Shipmaster and
  Fieldmaster can add their Ultra, up to 3 Sangheili Warriors and up to 2 Unggoy Auxiliaries.
- Copy limits: Epic Heroes 1, Battleline 6, others 3. Every CHARACTER has a Warlord option.
- Chosen of the Hierarchs (army rule, as EC's Sublime Strategist): +1CP at the start of each battle round if your
  Warlord has it. On the three Prophets, Thel 'Vadam, Rtas 'Vadum, Tartarus, the Shipmaster, Fieldmaster,
  Jiralhanae Chieftain and Yig-Yar Corsair-Talon.
- Rtas 'Vadum's Fleetmaster no longer gains CP: after both players have deployed, select up to two friendly
  Covenant units, excluding Fortifications; redeploy them, or place any of them into Strategic Reserves.
- Faction icon: `icons/armies/xenos-covenant-homebrew.png`, the Covenant symbol as a black silhouette on a
  transparent background, like New Recruit's own faction symbols. Replace the file (same name,
  PNG or SVG) to use another image.
- **Caste Doctrines** (revision 65): each battle round a SANGHEILI Sergeant issues up to 3 Caste Doctrines, a
  JIRALHANAE Sergeant up to 2 and any other Sergeant 1, each to its own unit or another friendly COVENANT INFANTRY
  unit within 6" (affected as though it contained that Sergeant); one Doctrine per unit at a time. Alpha's Roar
  (Jiralhanae Warpack) now lets JIRALHANAE Sergeants issue their Doctrines each player's turn, and Opportunists (Yig-Yar
  Hunting Talon) affects the unit the Doctrines are issued to.
- **[CLOSE-QUARTERS]** (revision 77): every weapon that had [PISTOL] has [CLOSE-QUARTERS] instead (11e treats them as
  identical) and links the game system's Close-quarters rule.
- **Character weapon choices** (revision 95), as the Emperor's Children Lord Exultant: the Jiralhanae Chieftain picks
  a Primary weapon (Chieftain's War Blade, or Chieftain's Gravity Hammer +10) and a Secondary weapon (Spiker, Bolt
  Spiker, Brute Shot, Mangler, or Skewer +10) independently, instead of fixed packages; the Yig-Yar Headtaker's
  precision rifle and the Yanme'e Hive Leader's gun are their Primary weapon. The Pack Alpha and Jiralhanae Auxiliary
  keep their Brute Shot and Spiker pairings.
- **Caste Doctrine Master** (Jiralhanae Chieftain, revision 95) now reads as a full Jiralhanae Sergeant: each battle
  round it issues up to 2 Jiralhanae Caste Doctrines, each to its own unit or to another friendly COVENANT INFANTRY unit
  within 6" (it used to say "to its own unit"). Its datasheet shows the Jiralhanae Doctrines, as the Hive Leader's does.
- **Unbroken Discipline** (Sangheili Warhost, Shields of the Sangheili; revision 94): with Sangheili Sergeants issuing
  3 Doctrines a round under the army rule, Doctrines no longer last the turn. Instead, while a unit is affected by a
  Doctrine from a SANGHEILI Sergeant, its attacks against your Worthy Foe re-roll hit rolls of 1.
- **Enhancements on the datasheet** (revision 93): while a stat-changing Enhancement or Upgrade is taken, the unit's
  datasheet in New Recruit shows the changed values: Stabilised Platform, Brood of the Queen and Elder Colony (+1 A),
  Blade of the Kaidon (+1 A, [PRECISION]), Blade of Sanghelios (+1 S and D), Ace Pilot (+1 BS), Consecrated War
  Harnesses (Unggoy Sv and Ld), Veteran Riders (+1 OC), Boosted Thrusters (+2" M), Ancestral Armour and Gravity Throne
  Shield (InSv 4+ and SP), Overcharged Shield Emitters and Shield Amplifier Array (SP). Changes that depend on the
  battle (Berserker's Rage while wounded; Trophy Standard and Rallying Sermon for the unit led) stay as text, and a
  Sergeant's or Auxiliary's own stat line is not changed. Stabilised Platform can no longer go on a TITANIC walker
  (the Scarab).
- **Yig-Yar Auxiliary Covenant Carbine** (revision 76): BS 3+ (was 2+), as the Marauders'.
- **Shipmaster and Fieldmaster** (revision 75) no longer do the same thing with Doctrines. The Shipmaster's Fleet
  Command (replacing Shipmaster's Command): once per turn, one friendly COVENANT VEHICLE or MOUNTED unit (excluding
  TITANIC units) within 12" is affected by a Sangheili Caste Doctrine for the phase; Flagship Command Throne adds a
  second such unit. The Fieldmaster's Field Command (replacing +1 Doctrine for a Sergeant): once per battle round, one
  friendly COVENANT INFANTRY unit within 6" can be affected by two Caste Doctrines at the same time that phase.
- **No Doctrines on TITANIC units** (revision 68): Chain of Command (Expeditionary Force), Fleet Command (was Shipmaster's Command),
  Flagship Command Throne and Holy Decree exclude TITANIC units (Scarab, Lich, Kraken, Mgalekgolo Goliath), so a
  Scarab can never take Sangheili Ambush's 5+ critical hits.
- **Jiralhanae Feel No Pain** (revision 67, points unchanged): every JIRALHANAE infantry unit, the Pack Alpha, the
  Jiralhanae Auxiliary and the Brute Chopper have Feel No Pain 5+; Tartarus, the Jiralhanae Chieftain and (revision 68)
  the Jiralhanae Entourage 4+. The
  Marauder and Prowler Command Barge (vehicles) have none. Tartarus's Chieftain of the Rukt Clan keeps only Sv 3+ for
  the unit he leads (its Feel No Pain 5+ is now what the unit has anyway).
- Army Rules and References: Caste Hierarchy, Shielding Trait, Chosen of the Hierarchs, Caste Doctrines (how they
  are issued), then one rule per species: Sangheili, Sangheili Special Operations, Jiralhanae, Yig-Yar, Unggoy and
  Yanme'e Doctrines (revision 40), then Plasma, Conversion, Gravity Slam, Siegebreaker, Wargear Costs and Transport
  Space. Weapons link Supercombine, Plasma and Siegebreaker, and the core rules.
- **Needler overhaul** (revision 73, homebrew/NEEDLER-REWORK.md): Supercombine is back. Since revision 74 it reads
  "each critical hit from a Supercombine weapon adds 1 mortal wound, whether or not the attack wounds", and every
  Supercombine weapon keeps [ANTI-INFANTRY 2+] (option C moved from critical wounds to critical hits, so the two do
  not stack on the same roll). Needler 18" A5 S3 AP0 D1 [ASSAULT] [IGNORES COVER] at the
  model's own BS (Sangheili 3+, Yig-Yar and Unggoy 4+), plus [ANTI-INFANTRY 2+] (revision 74); 2 Needlers A10; Pirate's Needler 18" A6 BS2+ S3 AP-1;
  Needle Rifle 36" A3 S4 AP-1 D2 [PRECISION] (Headtaker A4); Heavy Needler (Raider-Skiff) 24" A10 S4 AP-1 D1
  [IGNORES COVER]; Goblin Heavy Needle Cannon 30" A10 BS2+ S4 AP-1 D1 [IGNORES COVER]. No Needler has [SUSTAINED HITS]
  any more. The Vampire's Heavy Needle Cannon is a different weapon and is unchanged.
- 18 detachments with their DP and Force Disposition (see the detachments below). None is Unique.
  Enhancements appear only on eligible units of the chosen detachment; Upgrades that up to three units can
  take share one Enhancement selection. An attached unit can have only one Enhancement or Upgrade.
  Stratagem References follows the chosen detachments.

## 11th-edition wording sweep (revision 43)

Checked against the 11e core rules; meaning unchanged unless noted.

- **Engaged**: "within engagement range" is now "engaged with" (Dominating Presence, Shock Assault, Living Battering
  Ram, EMP Stomp, Raider Extraction). Battle-shock modifiers apply to "that roll", not "that test".
- **Surge moves** (core 21.02): Zealots' Vengeful Pursuit and Sacrificial Advance and the Sangheili Auxiliary's
  Vengeful Pursuit make a surge move of up to the rolled distance, instead of moving towards the closest enemy and
  ending within engagement range. A surge move cannot be made while battle-shocked.
- **Actions** (core 16) are started and completed: Rangers' Forward Operatives lets them start an action after an
  advance move, and starting one does not stop them shooting.
- **Raider-Skiff** (revision 58, 11e): Rapid Deployment lets units disembark after it advanced, using the rapid
  disembark mode (so they cannot charge); Raider Extraction needs both units unengaged; Fuel Rod Bombard is [BLAST].
- **Ingress**: Rapid Aerial Insertion (Spirit, Phantom, Lich, Raider-Skiff) triggers after the model makes an ingress
  move.
- **InSv**: wargear and rules that gave "a 4+ invulnerable save" give an InSv characteristic of 4+ (Combat Shield,
  Layered Colony Armour, Shielded by Faith, Ancestral Armour, Shield Wall, Gravity Throne Shield). Siegebreaker: the
  target's InSv characteristic is ignored for that attack.
- **Damaged** is the core ability (24.39): Scarab Damaged 10, Lich Damaged 12, Kraken Damaged 25, linked like Deadly
  Demise instead of printed as their own ability.
- **Transport Space** wording on the last four transports, same capacity: Revenant 1, Spectre 2, Prowler Command Barge
  8 (JIRALHANAE INFANTRY), Raider-Skiff 8 (SANGHEILI and JIRALHANAE models take up 2).
- Characteristics by abbreviation (BS, WS, A, D), [ASSAULT] in brackets, keywords in capitals (VEHICLE, AIRCRAFT,
  CHARACTER, SANGHEILI Sergeant...), benefit of cover, attached unit and bodyguard unit in lower case, 1" for 1 inch.

## 11th-edition wording (revision 5)

`homebrew/covenant-tools/wording_11e.py` rewrote the rules text in 11th-edition terms and removed sentences that only
repeated another rule (12,812 -> 11,916 words in datasheets and detachments, plus the army rules page):

- 11e terms: hit/wound/charge/advance rolls, critical hits, normal/advance/fall-back/charge/surge moves, engaged and
  unengaged, battle-shock rolls, save rolls, below starting strength, A/S/AP/D/OC/Ld/M/Sv characteristics, inches as ".
  Weapon abilities in prose are in brackets ([PRECISION]) and keywords in capitals (COVENANT INFANTRY unit).
- Removed as repeats: the Upgrade limit on every Upgrade (11e lets you take up to three of the same Upgrade); the
  Stealth Projector note (11e Stealth already needs every model); the Shield regeneration line on 11 vehicles (the army
  rule already gives VEHICLE and MOUNTED units D3+1); "these effects cease when this model is destroyed"; a
  once-per-phase limit on a Stratagem; "automatically successful hit rolls cannot trigger this"; "does not prevent
  another unit from using the same Doctrine".
- Rewritten by hand: Fanatical Doctrines and Devoted Sergeants (The Great Journey), Integrated Battle Groups, Scuttle to
  Cover (once per battle round for each YIG-YAR unit, as its last sentence said), Honour Duel, and the army rules page
  (Caste Hierarchy, Shielding Trait without the repeated Shielding Sequence and Empty Shields, Plasma, Siegebreaker,
  Supercombine as "1 mortal wound", Wargear Costs in one sentence).
- Every Upgrade can now be taken by up to three units, as 11e allows. Thirteen Upgrades that did not say "up to three"
  were limited to one before.

## Detachments (revision 12)

18 detachments, none Unique. Species detachments have a rule for the unit keyword (ELITE, BRUTE, GRUNT, JACKAL, DRONE,
HUNTER, ENGINEER) and one for the species keyword, which also reaches that species' Sergeants and Auxiliaries in
other units; where the species has Sergeants, that rule changes how they issue Doctrines.

| DP | Detachment | Disposition | Core of the rules |
|---|---|---|---|
| 3 | The Great Journey | Take and Hold or Purge the Foe | Purge the Foe added in revision 97. Fanatical Doctrines from SAN'SHYUUM; GRUNT units shoot and charge after advancing |
| 2 | Fleetborne Invasion | Take and Hold | Assault Disembark from Spirits, Phantoms and Liches; +1 OC near a vessel; Glassing Beam Stratagem (2CP, once per battle, a Shipmaster calls it: 2D6 mortal wounds on a 3+; 3D6 until revision 98). Covering Fire cut in revision 98, leaving six Stratagems |
| 2 | Sangheili Warhost | Priority Assets | Worthy Foe (+1 to wound); SANGHEILI Doctrines last the turn |
| 2 | Jiralhanae Warpack | Purge the Foe | +1 A after a charge; JIRALHANAE Sergeants issue a Doctrine in each player's turn |
| 2 | Covenant Expeditionary Force | Priority Assets | 2DP since revision 66; one disposition since revision 99 (Purge the Foe dropped). Chain of Command (revision 66): Sergeants can also issue Caste Doctrines to VEHICLE and MOUNTED units within 6" (its old 3/2 Doctrines to units within 6" is now the army rule); units within 6" of a friendly unit with another designation (ELITE, BRUTE... or VEHICLE) re-roll hit rolls of 1 |
| 2 | Armored Spearhead | Purge the Foe | VEHICLE Plasma weapons score critical hits on 5+; shoot after advancing or falling back; +1 SP regeneration |
| 2 | Swords of Sanghelios | Take and Hold | No JIRALHANAE or SAN'SHYUUM models. Revision 98: ELITE re-roll hit rolls against units within range of an objective; SANGHEILI Sergeants issue Doctrines to GRUNT units within 12"; a GRUNT unit under a Sangheili Doctrine gets +1 OC and re-rolls hit rolls of 1 |
| 1 | Yig-Yar Hunting Talon | Reconnaissance | JACKAL re-roll hit rolls against units below starting strength; Talons issue two Doctrines at once |
| 1 | Drone Hive Swarm | Reconnaissance | DRONE units shoot and charge after advancing or falling back; a Major's Doctrine also reaches another DRONE unit |
| 1 | Bonded Colony | Priority Assets | HUNTER models regain D3 wounds each Command phase; MGALEKGOLO re-roll wound rolls of 1 against VEHICLES and MONSTERS |
| 1 | Engineer Reclamation Detail | Take and Hold | Revision 98: every COVENANT unit regains +1 SP when it regenerates shields (+2 within 6" of a HURAGOK); Repair and Refit can restore D3+1 SP to a shielded unit within 6" |
| 1 | Grunt Levy | Take and Hold | +1 A for GRUNT units of 10+ models; Unggoy Sergeants' Doctrines reach GRUNT units within 6" |
| 1 | Siege Engines | Disruption | WALKERS shoot after advancing (no charge since revision 70), cross terrain up to 4", [IGNORES COVER] |
| 1 | Engines of Purification | Purge the Foe | TITANIC models ignore the Damaged penalty and re-roll hit rolls of 1; +D3 SP regeneration |
| 1 | Special Operations | Disruption | Spec Ops units have Stealth and issue Special Operations Doctrines to themselves |
| 1 | Hierarchs' Court | Priority Assets | +3" to SAN'SHYUUM abilities; HONOR GUARD and ENTOURAGE with a CHARACTER get +1 A and Feel No Pain 5+ |
| 1 | Fleet Aviation | Purge the Foe | Banshees, Vampires and Seraphs re-roll hit rolls of 1 (all hit rolls against FLY) and move 6" after shooting |
| 1 | Ghost Lances | Reconnaissance | MOUNTED units shoot and charge after advancing or falling back; mortal wounds after a charge |

- **Shield Save is a 2+ InSv** (revision 109). While a model has 1 or more SP it has InSv 2+; when that InSv stops an
  attack its Sv wouldn't have, the attack's Damage comes off its SP (excess to wounds). One save roll per attack instead
  of a save then a Shield Save. Mortal wounds and psychic attacks ignore Shields; Siegebreaker, which ignores InSv,
  ignores them too. Knock-on changes: Wrist Shield is SP 6 with the shield's InSv 4+ against attacks from within 12";
  Shields of the Sangheili is +1 starting SP for SANGHEILI models with Shields; Shields Unbroken and Harmonised Shields
  make an absorbed attack cost 1 SP instead of its Damage; Survival Above Honour keeps Wrist Shields at 2+ within 12".
- **Special Operations Auxiliary list** (revision 108). The codex's covert auxiliaries, which revision 3 had folded into
  species Specialist abilities, are one list again; every entry has the SPECIAL OPERATIONS keyword:

  | Entry | Pts | Loadout | Ability |
  |---|---|---|---|
  | Sangheili Special Operations Warrior | 20 | 2 Plasma Rifles, Sangheili Close Combat Weapon | Remote Destructive Device (D3 mortal wounds) |
  | Sangheili Stealth Operative | 25 | Plasma Rifle, Energy Sword | Stealth Projector (Active Camouflage, bearer) |
  | Jiralhanae Stalker | 25 | Spiker, Mangler, Brute Heavy Melee Weapon; FNP 5+ | Stalking Predator (re-roll charge rolls) |
  | Unggoy Infiltrator | 10 | Needler, Unggoy Close Combat Weapon | Forward Infiltration (its unit has Infiltrators) |

  Taken by the Sangheili Special Operations Team (up to 5; it is 3 Warriors again, revision 105's extra Warriors are
  these), Sangheili Swordmasters (1 per 2) and Sangheili Warrior Cadres (1 per 3 Warriors, in place of 2 Unggoy or
  Yig-Yar Auxiliaries). The list is not a species: its Sangheili entries go in ELITE units, and its entries never show
  in the species lists. Remote Destructive Device, Stalking Predator and Forward Infiltration are no longer Specialist
  abilities of the Sangheili, Jiralhanae and Unggoy Auxiliaries.
- **Decloak strike** (revision 107): a Stealth Projector's first shooting or fighting in the round gives [PRECISION]
  only ([LETHAL HITS] removed). Special Operations detachment, **Strike from the Shadows**: each time a Spec Ops unit is
  selected to shoot or fight while Cloaked, select [LETHAL HITS] or [SUSTAINED HITS 1] for its weapons until the end
  of the phase.
- **Special Operations Auxiliary** (revision 106): the codex's Special Operations Auxiliary list, one Sangheili
  Special Operations Warrior (20 pts; M7" T4 Sv4+ W2, SP 2, 2 Plasma Rifles, Remote Destructive Device for D3 mortal
  wounds; keywords Sangheili, Auxiliary, Special Operations). Sangheili Warrior Cadres can take 1 per 3 Warriors, in
  place of 2 Unggoy or Yig-Yar Auxiliaries, like a Jiralhanae Auxiliary: the one Sangheili Auxiliary an ELITE unit can
  take. Special Operations detachment: WARRIOR CADRE units are Spec Ops units too.
- **Stealth Projector is Active Camouflage** (revision 105). At the start of each battle round the bearer (Thel
  'Vadam, Headtaker, Blademaster) or the bearer's unit (Rangers, Swordmasters, Special Operations Team, Marksmen) becomes
  Cloaked: Stealth and Lone Operative (12"). The first time it shoots or fights in the round, its weapons have [LETHAL
  HITS] and [PRECISION] for that phase, and then it stops being Cloaked until the next battle round. The Sangheili
  Auxiliary's projector still gives its unit Stealth only. The Blademaster now carries a Stealth Projector.
- **Special Operations Team** (revision 105): adds up to 5 more Special Operations Warriors (30 pts each, 3-8 models),
  as the codex's Special Operations Auxiliary list did, instead of Sangheili Auxiliaries; no Auxiliary models.
- **Special Operations detachment** (revision 105): Spec Ops units (SPECIAL OPERATIONS, RANGER, ASSASSIN, BLADEMASTER)
  have Active Camouflage even without a projector, and become Cloaked at the start of each turn instead of each battle
  round (Stealth and the "Every Blade a Shadowmaster" Doctrine are gone). Silent Blade 15 pts (was 20); Advanced Active
  Camouflage 10 pts (was 15): when the unit stops being Cloaked, on a 4+ it stays Cloaked.
- **Sangheili Blademaster** (revision 103) is a Leader for Sangheili Assassins, and (revision 104) for the Sangheili
  Special Operations Team. It keeps Lone Operative while it is
  not leading a unit (the 11e rule only protects a unit that is not attached).
- **Unggoy Auxiliary Proximity Detonation** (revision 102): D3+1 mortal wounds on a 3+ (was D3+3). The Suicide Grunts'
  own Proximity Detonation stays at D3.
- **Rules Notes removed** (revision 101): the Mgalekgolo Goliath's "select one profile before selecting targets" note
  is gone (the 11e core rule for weapons with several profiles already covers it), and the builder no longer adds a
  Rules Notes entry to any datasheet.
- **Wraith, Shared Targeting Data** (revision 100): under 11e indirect shooting (10.07) hit rolls cannot be re-rolled,
  so the old re-roll did nothing for the mortar. Now, against a target another friendly COVENANT unit can see, its
  indirect attacks fail only on an unmodified 1-3 even after a normal move (the core rule needs it to stay
  stationary); its other shooting still re-rolls the hit roll. Advancing still rules out indirect shooting.
- Force Dispositions follow the DP (revision 99): a 1DP or 2DP detachment has one, a 3DP detachment two. The
  validator checks it, so a detachment whose DP changes must have its dispositions changed with it.
- Swords of Sanghelios: once it is chosen, New Recruit hides every JIRALHANAE and SAN'SHYUUM unit, and the Jiralhanae
  Pack Alpha and Jiralhanae Auxiliary options in other units (revision 96; before, they were offered and showed an
  error). One already in the army before the detachment was chosen still shows the error.
- Upgrades that name unit types (VEHICLE, WALKER, TITANIC with Shields, Banshee/Vampire/Seraph, SPECIAL OPERATIONS,
  RANGER or ASSASSIN INFANTRY...) carry an `eligible` rule in `detachments.json`: `all` keywords, `any` keywords,
  datasheet `names` and `sp` (needs Shields). Upgrades never go on CHARACTER, Sergeant or Auxiliary entries.
- Enhancements without a restriction fit any CHARACTER that is not an Epic Hero.

## Detachment overhaul (revision 11)

Four detachments are kept and rewritten: The Great Journey, Fleetborne Invasion, the Sangheili Warhost and the
Jiralhanae Warpack. The other eight (Covenant Expeditionary Force, Yig-Yar Hunting Talon, Shadow Cell, Armored
Spearhead, Grunt Levy, Drone Hive Swarm, Bonded Colony, Engineer Reclamation Detail) are removed. Each species
detachment has a rule for its unit keyword and one for its species keyword, which also reaches that species'
Sergeants and Auxiliaries in other units, including a change to how that species' Sergeants issue Doctrines.

- **The Great Journey (3DP, GRUNT, Take and Hold; Purge the Foe added in revision 97).** Fanatical Doctrines: once per turn each SAN'SHYUUM model gives
  one COVENANT INFANTRY unit within 6" a Fanatical Doctrine until the end of the turn (Shielded by Faith 4+
  invulnerable save, Claim the Sacred Path +2 OC, Wrath of the Prophets [SUSTAINED HITS 1]; Armour of the Faithful
  is gone). Fevered Pilgrimage: GRUNT units can shoot and charge after advancing. Devoted: UNGGOY Sergeants issue a
  Fanatical Doctrine each battle round as well as their Caste Doctrine. The Stratagems target GRUNT units instead of
  units affected by a Fanatical Doctrine; Martyr's Zeal replaces the Fevered Pilgrimage Stratagem. 3DP needs Strike
  Force (Incursion gives 2DP).
- **Fleetborne Invasion (2DP, Take and Hold).** Invasion Vessels are the Spirit, Phantom and Lich (not the Kraken).
  Drop Assault: units disembarking from a vessel that did not arrive from reserves this turn can make an Assault
  Disembark move (11e core 18.06) and still charge. Beachhead: +1 OC for COVENANT INFANTRY within 6" of a vessel,
  replacing Landing Force. New Stratagems: Hot Drop (2CP, Assault Disembark on the turn of arrival),
  Gravity-Lift Insertion (Shock Disembark after the vessel advanced) and Strafing Run (six D6, twelve for a Lich,
  a mortal wound on each 4+ against a unit the vessel moved over). Cut: Orbital Descent Vector (the datasheets'
  Rapid Aerial Insertion already does it), Launch the Second Wave, Renewed Glassing Authorisation, Fleet Command
  Network, and three of the seven Enhancements.
- **Sangheili Warhost (2DP, ELITE, Priority Assets).** Worthy Foe: one enemy unit each battle round, +1 to wound for
  ELITE units against it. Shields of the Sangheili: SANGHEILI models with Shields get +1 starting SP, units with SANGHEILI
  models add 1 to battle-shock rolls, and Doctrines issued by SANGHEILI Sergeants last until the end of the turn.
  Exultant and Honour-Bound Veterans are gone. Enhancements: Blade of the Kaidon, Mark of Glory (1CP when the
  bearer's unit destroys the Worthy Foe), Kaidon's Shield Generator, Hunter's Eye.
- **Jiralhanae Warpack (2DP, BRUTE, Purge the Foe).** Bloodlust: +1 A on melee weapons after a charge move. Pack
  Dominance: units with JIRALHANAE models re-roll charge rolls, and JIRALHANAE Sergeants issue a Doctrine in each
  player's turn. Pack Encirclement is gone. Pin the Prey is 2CP; Hold Them Fast forces a Desperate Escape test.
- Enhancement restrictions read "SANGHEILI model only", "SAN'SHYUUM or UNGGOY model only" or name a datasheet
  ("Sangheili Shipmaster model only"); they go on CHARACTERS that are not Epic Heroes.

## Keywords (revision 10)

- As in the core rules (02.05.01), a unit has the keywords of all its models, Sergeants and Auxiliaries included: a
  Sangheili Warrior Cadre with an Unggoy Auxiliary is also an UNGGOY unit. New Recruit adds the species keyword to the
  unit while it includes such a model.
- Each species' own datasheets also have a unit keyword that their Sergeant and Auxiliary models do not: GRUNT
  (Unggoy), ELITE (Sangheili), BRUTE (Jiralhanae), JACKAL (Yig-Yar and T'vaoan), DRONE (Yanme'e), HUNTER (Mgalekgolo)
  and ENGINEER (Huragok), the names the detachments' Unique tags use. BRUTE was taken off the Pack Alpha and the
  Jiralhanae Auxiliary. The Goblin Battlesuit (UNGGOY) is GRUNT and the Yig-Yar Raider-Skiff is JACKAL.
- Rules that target a species' units use its unit keyword: the detachment rules for ELITE, BRUTE and GRUNT units, the
  Unggoy Deacon's Voice of the Deacon and Religious Authority (GRUNT), Consecrated War Harnesses (GRUNT), the
  Raider-Skiff's Raider Extraction (JACKAL) and the Yanme'e Major's Control Node (DRONE). Rules about models ("each
  SANGHEILI model") keep the species keyword.

## Sergeant and Auxiliary weapons (revision 8)

Sergeants and Auxiliaries pick their weapons one slot at a time, as the Emperor's Children Obsessionist ("Melee weapon",
"Sidearm"): "Ranged weapon", "Sidearm", "Melee weapon" and "Wargear", one weapon per option. Since revision 58 every
Sergeant and Auxiliary uses these slots, even for a weapon that never changes (the Pack Alpha's Mangler as its
Sidearm; the Unggoy Ultra's, Yig-Yar Auxiliary's, Yanme'e Major's and Huragok's melee weapons), and their keyword
box is named after the model ("Yig-Yar Talon Keywords"), as the Auxiliaries' are.

- Yig-Yar Talon (revision 58): Ranged weapon (Needler, or a [PRECISION] weapon: Covenant Carbine, Needle Rifle,
  Particle Beam Rifle or Stalker Rifle), Sidearm (Plasma Pistol), Melee weapon (Yig-Yar Plasma Sabre or Close Combat
  Weapon) and Wargear (Wrist Shield). A [PRECISION] weapon clears the Wrist Shield slot; the Plasma Pistol and Close
  Combat Weapon go with a [PRECISION] weapon and the Plasma Sabre with the Needler (New Recruit errors).
- Jiralhanae Pack Alpha (revision 58): a Brute Shot is carried with a Brute Heavy Melee Weapon and a Spiker with a
  Brute Close Combat Weapon; it takes a Gravity Hammer or an Officer Shield Generator, not both.

- Swaps that replace more than one weapon follow the codex: 2 Plasma Pistols, 2 Plasma Rifles or 2 Needlers replace the
  Plasma Pistol too; Twin-linked Energy Swords replace every weapon; an Energy Sword (Sangheili Auxiliary) replaces the
  Storm Rifle; a Gravity Hammer replaces the Spiker; a Bolt Spiker, Brute Shot or Skewer (Jiralhanae Auxiliary) replaces
  the Mangler and needs a Brute Heavy Melee Weapon. Taking one empties the slot it replaces, and New Recruit shows an
  error until that weapon is removed.
- Pairings the codex does not allow show an error, e.g. a Pack Alpha's Brute Shot with a Brute Heavy Melee Weapon.
- The Yig-Yar Talon's swap replaces all three items at once, so it stays one list ("Covenant Carbine, Plasma Pistol and
  Yig-Yar Close Combat Weapon"). The T'vaoan Auxiliary's packages, which cannot be combined, use the codex names
  (Rifleman, Carbine, Demolitionist, Shield Raider, Twin-Blade...).
- Combined names read "A, B and C" everywhere.
- In the Tormentor layout, each legal combination is one Auxiliary model type.

## Unit layout (revision 26)

Back to the layout before revision 13, with the Sergeant on top of every unit:

1. **Sergeant**: one optional choice; its weapon choices open underneath.
2. **Models**: the unit's model counter, plus model types with other weapons (up to 1 for every 3 models). The
   Sangheili Warrior Cadre (revision 54): Sangheili Minors (Storm Rifle and Plasma Pistol) and Minors with Plasma
   Rifles are counters; a Sangheili Minor (Covenant Carbine or Needler) and a Sangheili Major (Plasma Repeater, or Fuel
   Rod +10) are added with "+" and their weapon picked on the model. 1 per 3 models for each special type. Entry IDs
   follow revisions 38-39, so saved lists keep what they can. Since revision 59 each "1 for every N models" type, and
   the Marauders' Wrist Shields (1 per model), offers only what the current unit size allows, as the Auxiliary slots
   do: a 3-model Cadre shows "Sangheili Major (0/1)", a 6-model Cadre "(0/2)".
3. **Auxiliary**: add an Auxiliary model ("+"), then choose its weapons (Ranged weapon, Sidearm, Melee weapon,
   Wargear) and its Specialist ability on that model. The Auxiliary Slots total still applies.

Every unit, the Jiralhanae Assault Pack included (revision 35), uses this layout. Revisions 13-25 tried the Tormentor
layout (Auxiliaries as counters, one per loadout) on every unit, then a size tick and weapon swaps; all of it is
undone.

## Phantom and Spirit (revision 45)

The two dropships' stat lines were the wrong way round for their models: the Phantom is now the big one.

| | M | T | Sv | W | Ld | OC | SP (regen) | Transport Space | Pts |
|---|---|---|---|---|---|---|---|---|---|
| Phantom | 14" | 11 | 3+ | 16 | 7+ | 0 | 6 (D3+2, Phantom Shield) | 30, at most 2 VEHICLE | 160 |
| Spirit (Dedicated Transport, revision 46) | 16" | 9 | 3+ | 10 | 7+ | 0 | 4 (D3+1) | 24, at most 1 VEHICLE and 2 MOUNTED | 120 |

Each keeps its own weapons and abilities (Phantom: 3x Medium Plasma Cannon, Suppressive Barrage; Spirit: Heavy Plasma
Cannon, Gravity-Lift Screen). Revision 46: the Spirit is the Dedicated Transport (it must start the battle with a
unit embarked) and the Phantom is an ordinary VEHICLE.

## Dropships as aircraft (revision 48)

The Phantom and the Spirit are AIRCRAFT (VEHICLE, AIRCRAFT, FLY, TRANSPORT; the Spirit is still the Dedicated
Transport). They stay aircraft for the whole battle: they start in strategic reserves with their passengers, arrive by
ingress move, and go back to strategic reserves at the end of your opponent's turn, taking anyone still aboard.

- **Dropship Assault:** they can make ingress moves from the first battle round. The ship counts toward the strategic
  reserves points limit; its passengers do not. Each unit that disembarks makes an assault disembark move, must be set
  up more than 6" from all enemy units, and can still charge that turn.
- **Rapid Aerial Insertion:** after its ingress move, the ship can make a normal move of up to 8", even though it is an
  AIRCRAFT, but not end it within 6" of an enemy model.
- OC 0 (revision 49), like other aircraft.
- A Phantom can still start the battle inside a Lich or Kraken, and get out of it, even though it is an AIRCRAFT
  (written on the Lich and Kraken).
- Fleetborne Invasion reworked for them (revision 51): Drop Assault lets units re-roll charges the turn they disembark
  from an Invasion Vessel, and gives units leaving a Lich the assault disembark and charge the dropships already have;
  Danger Close (1CP, replaces Hot Drop) sets a disembarking unit up more than 3" from enemies instead of 6"; Covering
  Fire (1CP, replaces Gravity-Lift Insertion) lets the vessel use Fire Overwatch for 0CP until your next turn; the
  Orbital Homing Beacon sets a vessel up within 8" of the bearer, like the Shipmaster.

## Counted weapons (revision 41)

A model with several identical weapons now has that many of one weapon, as on the official Land Raider ("2x
Godhammer Lascannon"), instead of one combined profile. The codex prints such a group as one profile with the
group's total attacks, so each weapon gets its share and the total is unchanged:

| Datasheet | Was | Now |
|---|---|---|
| Phantom | Medium Plasma Cannons A12 | 3x Medium Plasma Cannon A4 |
| Vampire | Medium Plasma Cannons A6 | 2x Medium Plasma Cannon A3 |
| Scarab | Pek-pattern Plasma Cannons A12 | 3x Pek-pattern Plasma Cannon A4 |
| Blisterback Siege Crawler | Heavy Plasma Cannons A6 | 2x Heavy Plasma Cannon A3 |
| Marauder | Bolt Spikers A6, Rapid Fire 6 | 2x Bolt Spiker A3, Rapid Fire 3 |
| Marauder, Prowler Command Barge | Plasma Repeaters A4 | 2x Plasma Repeater A2 |
| Sangheili and T'vaoan models | Plasma Rifles A6, Needlers A8, Plasma Pistols A2 | 2x Plasma Rifle A3, 2x Needler A4, 2x Plasma Pistol A1 |
| Kraken | Port/Starboard Shade Turret I-III | 6x Shade Turret (same profile) |
| Lich | Port/Starboard Plasma Turret I-II | 4x Plasma Turret (same profile) |

In a weapon choice or loadout package (the Ultra's "2 Plasma Rifles", the T'vaoan "Rifleman"), the option holds the
weapons: 2 Plasma Rifles > 2x Plasma Rifle. Usze's "Plasma Rifles - Usze" is a hero weapon and stays one profile.

Revision 42: the Brute Chopper's Bolt Spikers are one twin-mounted weapon, A4, Rapid Fire 3, [TWIN-LINKED] (was A6,
Rapid Fire 6). The Wraith's Heavy Anti-tank Plasma Cannon is Damage 6 (was D3+6).

## Auxiliaries of the unit's own species (revision 37)

A unit never takes Auxiliaries of its own species: no Sangheili Auxiliaries in ELITE units, no Unggoy Auxiliaries in
GRUNT units, no Jiralhanae Auxiliaries in BRUTE units, and so on (army rules, Caste Hierarchy; `UNIT_KEYWORD` in the
builder filters every Auxiliary allowance). The Sangheili Swordmasters lose their Sangheili Auxiliaries; the Special
Operations Team is the exception and keeps up to 5 (revision 38).

The Auxiliary Slots total shows the number of Auxiliary models (revision 38): a Grunt Cadre has 1 slot per 5 Unggoy
Warriors (a Sangheili or Jiralhanae takes 1, a Yig-Yar or T'vaoan half, so 2 of them fit), and a Sangheili Warrior
Cadre has 2 per 3 Warriors (2 at 3 models, 4 at 6; a Jiralhanae takes 2).

## Points (revision 24)

Prices are set against comparable 11th-edition units (points per model, each SP counted as about half a wound), e.g.
Sangheili Warrior against an Intercessor (16), Swordmaster against a Flawless Blade (32), Mgalekgolo against a
Carnifex (90), Wraith against a Leman Russ (160), Banshee against a Storm Speeder (105). Sergeants stay optional and
paid, but cheap.

| Group | Prices |
|---|---|
| Sergeants | Sangheili Ultra 15, Shadowmaster 20, Yig-Yar Talon 10, Pack Alpha 10, Unggoy Ultra 5, Yanme'e Major 5 |
| Auxiliaries | Unggoy 5, Yig-Yar 5, T'vaoan 15, Sangheili 15, Jiralhanae 20, Yanme'e 5 (revision 80), Huragok 15 (revision 36: every price is a multiple of 5) |
| Sangheili infantry | Warrior Cadre 50/100, Swordmasters 55/110, Zealots 125/250, Honor Guard 100, Rangers 45, Assassins 75/150, Special Operations Team 110 |
| Other infantry | Drone Swarm 40/80/120 (revision 81), Raider Swarm 60/120, Strike Swarm 65/130 and Bombardier Swarm 80/135 (revision 90), Marauders 55, Shock Pack 90/180, Entourage 80, Butchers 65/120, Skirmishers 150, Corsairs 65/130, Marksmen 90/170, Unggoy Heavy Weapons Team 75/150; Grunt Cadre, Assault Pack, Heavy Weapons Pack, Linebreakers, Unggoy Zealots, Suicide Grunts unchanged |
| Mgalekgolo | Bond-Brother Pair 200, Assault Pair 180, Artillery Pair 190, Goliath 300 |
| Characters | Chieftain 100, Blademaster 80, Headtaker 60, Yanme'e Hive Leader 65 (revision 90); Prophets of Truth 130, Regret 110, Mercy 95; Thel 'Vadam 150, Tartarus 150, Champions of the Arbiter 160 |
| Vehicles | Wraith 170, Spirit 120 (revision 45), Shadow 85, Banshee 100, Seraph 220, Vampire 150, Blisterback 200, Goblin 160, Locust 140, Marauder 130, Prowler 150, Raider-Skiff 80, Ghost 40, Revenant 75, Spectre 70, Brute Chopper 70 each, Scarab 700, Lich 700; Phantom 160 (revision 45), Kraken 2000 unchanged |

The points steps (revision 23) apply on top of these prices.

Sangheili Zealots (revision 72) can add up to 2 Unggoy Auxiliaries for every 5 Zealots (up to 4 in a unit of 10).
Revision 77 reworks them as the shielded sword fanatics: a Zealot Personal Shield (SP 3) on every model, any number
can take an Energy Sword in place of the Storm Rifle and Close Combat Weapon, 1 in 5 can take a Fuel Rod (+10; it
keeps its Close Combat Weapon, not an Energy Sword, since revision 79), and Fanatical Assault (charge after advancing) replaces Sacrificial Advance. Vengeful Pursuit
and the 125/250 points stay. Revision 78 drops the 2 Plasma Rifles option.

## Raider Swarm and Bombardier Swarm (revision 85)

- **Yanme'e Raider Swarm** gains **Engulfing Swarm**: models in enemy units engaged with it have OC 0, and each time
  such an enemy unit is selected to make a fall-back move, roll a D6: on a 3+ it cannot make that move this phase.
- **Yanme'e Bombardier Swarm** (new, 55/110 for 5-10, Sergeant: Yanme'e Major, no Auxiliaries; M12" T3 Sv6+ W1 Ld8+
  OC1; GRENADES). Revision 86: Drone Grenade Launcher 18" A D3 BS4+ S6 AP-1 D1 [BLAST] Plasma (AP1) and Drone Claws;
  **Bombardier Payload** (revision 89, worded as the Cerastus Knight Lancer's Shock Charge): "You can target this
  unit with the Explosives Stratagem for 0CP, and can do so even if you have already targeted a different unit with
  that Stratagem this phase." The revision 85 Plasma Bombing Run is gone. The Hive
  Leader can lead it.

## Yanme'e Drone Swarm (revision 81)

The cheap, fast, hard-to-hit Battleline screen (the Raider Swarm is the assault drones, the Strike Swarm the guns):

- 5-15 models: 40 / 80 / 120 points (6-10 models 80, 11-15 models 120). OC 1.
- For every 5 models, 1 can replace its 2 Plasma Pistols with a Needler or a Plasma Rifle (one limit for both).
- **Swarm Cover** (replaces Synaptic Host, which repeated the Major's Control Node): while the unit has more than 6
  models, its models, and the models (excluding JIRALHANAE and MGALEKGOLO models) of friendly COVENANT INFANTRY units
  within 3", have Stealth. Stealth works only when every model in a unit has it, so a unit with a Jiralhanae or
  Mgalekgolo model in it does not benefit.
- **Swarming Flight** (11e): each time the unit takes to the skies, it does not subtract 2" from the move.
- The Yanme'e Major still gives +1 BS and WS through Control Node.

## Yanme'e expansion (revision 69)

Three new DRONE datasheets join the Drone Swarm, and the Yanme'e Auxiliary gets weapon choices and a third Specialist
ability. All new units are YANME'E DRONE INFANTRY FLY, so the Drone Hive Swarm detachment, Hive Link and the Yanme'e
Doctrines cover them.

| Datasheet | Points | Role | Profile | Weapons | Abilities |
|---|---|---|---|---|---|
| Yanme'e Hive Leader (CHARACTER) | 60 | Leader of the Drone, Raider and Strike Swarms | M12" T4 Sv4+ W4 Ld6+ OC1 | Hive Leader's Plasma Rifle 15" A4 BS3+ S6 AP-2 D1 (or a Needler), Hive Leader's Talons A4 WS3+ S4 AP-1 | Deep Strike, Scouts 8"; Hive Command (a YANME'E Sergeant for Doctrines, up to 2 a battle round); Hive Pheromones (led unit +1 OC, re-roll advance rolls) |
| Yanme'e Raider Swarm | 55/110 (5-10) | Deep-striking assault | M12" T3 Sv5+ W1 Ld8+ OC1 | Plasma Pistol, Raider Claws A3 WS4+ S4 AP-1 | Deep Strike; Diving Assault (+2 to charge rolls in a turn it made an ingress move); Break Contact (fall back up to 6" at the end of the Fight phase if engaged) |
| Yanme'e Strike Swarm | 55/110 (5-10) | Mobile fire support | M12" T3 Sv6+ W1 Ld8+ OC1 | Plasma Rifle; 2 per 5 models can take a Needler | Scouts 8"; Strafing Run (normal move up to 6" after shooting, then no charge) |

- Both swarms take a Yanme'e Major as their Sergeant and no Auxiliaries, like the Drone Swarm.
- The Yanme'e Major's Control Node now improves BS and WS for every other YANME'E model in its DRONE unit (it named
  "Yanme'e Drone" models, so it missed the new swarms).
- The Hive Leader shows its Yanme'e Doctrines in a Caste Doctrines box, as Sergeants do.
- Yanme'e Auxiliary: Ranged weapon Plasma Rifle, 2 Plasma Pistols or Needler (free); Specialist ability Targeting
  Relay (free), Hive Engineer (+5, revision 83; was Forward Swarm) or Harrying Swarm (free since revision 80, 5pts base: each time an enemy unit declares a charge that targets
  this model's unit, subtract 1 from that charge roll).
- New Needlers use today's profile without [SUPERCOMBINE]; they follow whatever the Needler rework decides.

## Plasma and Transport Space (revision 13)

- Plasma's rule text is one sentence (no "Plasma (DX) / Plasma (APX):" heading or blank first line in New Recruit's
  popup). Every weapon with Plasma (DX) or Plasma (APX) links it.
- Transport Space (army rule, revision 32): INFANTRY 1, HUNTER INFANTRY 5, MOUNTED 4, VEHICLE 8. A transport with a
  capacity in Transport Space carries any mix up to that total, within its datasheet's limits. AIRCRAFT, TITANIC and
  TRANSPORT VEHICLE models cannot be carried unless a datasheet says so.

| Transport | Transport Space | Limits |
|---|---|---|
| Phantom | 30 | at most 2 VEHICLE |
| Spirit | 24 | at most 1 VEHICLE and 2 MOUNTED |
| Shadow | 8 | INFANTRY (no HUNTER) and 1 MOUNTED; no VEHICLE |
| Scarab | 20 | INFANTRY only |
| Lich | 48 | at most 4 VEHICLE; can carry 1 Phantom with its embarked units |
| Kraken | 264 | at most 8 VEHICLE; can carry 1 Phantom with its embarked units |

The Revenant, Spectre, Raider-Skiff and Prowler Command Barge keep their infantry capacities. Since revision 91,
each Jiralhanae Linebreaker model takes up 3 Transport Space (a full unit of 4 Linebreakers, a Pack Alpha and an
Auxiliary takes 14); every other INFANTRY model takes 1. Every transport counts Transport Space, so this applies to all
of them; the Raider-Skiff's own "SANGHEILI or JIRALHANAE take 2" now adds "each Jiralhanae Linebreaker 3" (revision 92),
and the Prowler Command Barge still cannot carry Linebreakers.

## Shipmaster and Fieldmaster (revision 21)

Single-model Leaders again (revision 20's bodyguard and Unggoy specialists were dropped), with no Sergeant or
Auxiliary retinue. Glassing Beam and Call in Reinforcements are gone.

| Unit | Points | Abilities |
|---|---|---|
| Sangheili Shipmaster | 90 (was 155) | Shipmaster's Command; Fleet Coordination: once per battle round a unit arriving from strategic reserves can be set up within 9" of the Shipmaster |
| Sangheili Fieldmaster | 95 (was 180) | Field Command: once per battle round a Sergeant within 6" issues one more Caste Doctrine; Rally the Line: a battle-shocked INFANTRY unit within 6" recovers in your Command phase |

## Points steps (revision 23)

As in the Skaven catalogue, some datasheets cost more from a given copy on (`repeat_cost` in `datasheets.json`,
e.g. "+10pts from the 3rd copy"). New Recruit raises that copy's points.

| Step | Datasheets |
|---|---|
| +5 from the 4th copy | Jiralhanae Assault Pack, Yig-Yar Marauders |
| +5 from the 3rd copy | Huragok Engineer, San'Shyuum Advisor, T'vaoan Raider, Yig-Yar Corsair-Talon, Yig-Yar Headtaker |
| +10 from the 3rd copy | Jiralhanae Chieftain, Sangheili Blademaster, Fieldmaster and Shipmaster; Special Operations Team, Swordmasters, Assassins, Yig-Yar Marksmen, Jiralhanae Linebreakers and Shock Pack; Banshee, Marauder, Prowler Command Barge |
| +15 from the 3rd copy | Sangheili Zealots, Honor Guard, T'vaoan Skirmishers; Wraith, Vampire, Goblin Battlesuit, Locust |
| +20 from the 3rd copy | Mgalekgolo Bond-Brother, Assault and Artillery Pairs |
| +25 from the 2nd copy | Mgalekgolo Goliath, Blisterback Siege Crawler, Seraph |
| +50 from the 2nd copy | Scarab, Lich |

No step: Epic Heroes (one copy), the other Battleline units, core infantry (Warrior Cadre, Rangers, Grunt units,
Corsairs, Butchers, Heavy Weapons teams, Entourage), Unggoy Deacon, Ghost, Brute Chopper, Revenant, Spectre,
transports, fortifications and the Kraken.

## Character weapons, Cleave and Expeditionary Force (revision 31)

**Character and Epic Hero weapons** get their own names and a modest boost (usually +1 A and +1 BS/WS):

| Model | Weapons |
|---|---|
| Sangheili Shipmaster (100 pts) | Shipmaster's Plasma Repeater A3 BS2+, Ancestral Energy Sword A5 WS2+, Plasma Pistol BS2+ |
| Sangheili Fieldmaster (105 pts) | Fieldmaster's Plasma Rifle A4 BS2+, Ancestral Energy Sword A5 WS2+, Plasma Pistol BS2+ |
| Sangheili Blademaster | Blades of the Kaidon A8, adds [LETHAL HITS] |
| Jiralhanae Chieftain (110 pts) | Guns BS3+ (Spiker A3), Chieftain's War Blade A4 WS2+, Chieftain's Gravity Hammer A2 WS2+ |
| Yig-Yar Corsair-Talon | Pirate's Needler A5 BS2+, Plasma Sabre A4 WS2+ |
| Yig-Yar Headtaker | +1 A on each precision rifle |
| T'vaoan Raider | Plasma Rifles BS2+, Raider's Sabres A5 WS2+ |
| Unggoy Deacon | Plasma Pistol BS3+, Deacon's Staff A3 WS4+ S4 |
| San'Shyuum Advisor | Energy Staff A3 WS4+ S5 AP-1 D2, new Gravity Pulse pistol 12" A2 S5 AP-1 |
| Prophet of Truth (140 pts) | Hierarch's Throne Cannons BS2+ AP-2 |
| Prophet of Regret (120 pts) | Crusader's Throne Cannons A8 AP-2 |
| Prophet of Mercy | Throne Cannons BS3+, Gravity Throne WS4+ |
| Thel 'Vadam | Arbiter's Plasma Rifle A4 |
| Rtas 'Vadum | Fleetmaster's Carbine A3, Rtas's Energy Sword A6 |
| Champions of the Arbiter | N'tho's Carbine A3, Usze's Plasma Rifles A8, Energy Swords A5 |
| Tartarus (160 pts) | Fist of Rukt - strike A5 [CLEAVE 2]; new Fist of Rukt - shockwave 12" A3 S8 AP-2 D2 [BLAST 1] |

The Special Operations Team and T'vaoan Skirmishers now borrow their Plasma Rifle from the T'vaoan Auxiliary (same
A3 BS3+ profile the Fieldmaster had).

**[CLEAVE]** (core rule; +X attacks for every 5 models in a single target): Brute Close Combat Weapon, Brute Heavy
Melee Weapon, Gravity Hammer, Chieftain's weapons, Chainwheel, Honor Guard Pike, Heavy Plasma Melee Weapon,
Mgalekgolo Shield Bash and Crushing Shield [CLEAVE 1]; Fist of Rukt and Goliath Crushing Claws (sweep) [CLEAVE 2].
The Mgalekgolo Bond-Brother Pair's (revision 63) and Artillery Pair's (revision 64) Shield Bash have no [CLEAVE]; the
Assault Pair's Crushing Shield keeps [CLEAVE 1].

**Covenant Expeditionary Force:** Liaison Officer replaces Veteran of Many Worlds (units within 6" of the bearer's unit
always count for Combined Arms); Coordinated Strike, Armoured Escort and Combined Assault use designations; Joint
Assault replaces Focused Fire (+1 to wound in melee against a unit also engaged with another designation); Extended
Command Net replaces Change of Command (a Sergeant's Caste Doctrines reach 12" for a phase).

## Healing (revision 34)

Healing follows the 11e core rule (02.02.04): a unit that heals X regains up to X lost wounds on its wounded models, and
once they are all at full wounds each further wound revives one destroyed non-CHARACTER model with 1 wound; a model
that heals only regains its own wounds. Reinforce the Levy (Grunt Levy) and Endless Hive (Drone Hive Swarm) now read
"your unit heals D3+2 / D3+1"; Colony Regeneration (Bonded Colony) and Repair and Refit (Huragok Engineer) heal the
model; Biological Restoration (Huragok Auxiliary) heals one model D3 and once per battle revives one model instead.
Shield regeneration (lost SP) is not healing and is unchanged.

## Frame (revision 15)

FRAME (core rules 17.02) is for models without a base and some other large models. It is on the vehicles and
mounted models, the Scarab, Lich, Kraken, Deployable Turret and Barricade, and now also the Locust and the
Mgalekgolo Goliath. The Goblin Battlesuit is a based walker, like a Dreadnought, and has no FRAME. The game system
has the keyword but no rule text. FRAME is a keyword only (revision 61): the short Frame rule that revisions 15-60
linked on every FRAME unit is gone, so it no longer shows among the unit's rules.

## House weapon standard (revision 6)

Weapons follow `homebrew/house_dice.py`, the 11e codex style also used for Skaven and Black-Flag: D6 damage becomes
D3+X and random attacks become fixed, with [BLAST 1] or [BLAST 2].

| Weapon | Was | Now |
|---|---|---|
| Fuel Rod (S10) | D D6 | D D3+2 |
| Fuel Rod Cannon Array (S12) | D D6 | D D3+3 |
| Focus Cannon | D D6+2 | D D3+4 |
| Heavy Anti-tank Plasma Cannon (S16) | D D6+2 | D D3+6 |
| Emim-pattern Focus Beam (S18) | D D6+4, Plasma (D6) | D D3+8, Plasma (D3+2) |
| Light Plasma Mortar | A D6+1, Blast | A4, Blast 1 |
| Heavy Plasma Mortar (Mgalekgolo / Wraith) | A D6+2 / D6+3, Blast | A5 Blast 1 / A6 Blast 2 |
| Fuel Rod Bombard, Goblin Grenade Launcher | A D6+2, Blast | A5, Blast 1 |
| Mgalekgolo Assault Cannon | A D3+2, Blast | A4, Blast 1 |
| Plasma Charge, Ultra-heavy Plasma Cannon | A D6+3, Blast | A6, Blast 2 |
| Annihilator Siege Missile Battery, Shardstorm Launcher | A D6+6, Blast | A9, Blast 2 |
| Plasma Beam (Scarab) | A D3+1 | A3 |

## Choices made where the codex is open

- Sergeants are optional (0-1). "Add 1 model from the ... Auxiliary lists" is up to 1.
- "Add up to N additional models - X pts" adds X points for any number of extra models; "Add N additional
  models - X pts" (no "up to") allows only the two sizes.
- Marauders' Wrist Shields are counted on the unit ("3x Wrist Shield", +5 pts each, not on Carbine models). Since
  revision 58 they sit at the bottom of the unit, as the Skaven optional wargear, with a "Carried by" pick of the
  Marauder types that carry them. New Recruit multiplies a pick's limits by the number of shields, so the pick is
  optional.
- T'vaoan Skirmishers pick their loadout package as a model type for each model.
- A Plasma Rifle swapped onto Special Operations Team and T'vaoan models uses the Sangheili BS 3+ profile.
- Sworn Protector's "A unit cannot contain more than one Jiralhanae Bodyguard" now reads "more than one model with
  this ability".

## Open points in the codex text

- **Gravity Slam** (undefined in v5.5.0) is defined in the army rules (revision 29, 11e wording in revision 62): each
  time a unit fights, if it selected one or more Gravity Slam weapons, roll a D6 for each enemy unit engaged with the
  models using them, before resolving attacks; on a 3+ it suffers D3 mortal wounds and must make a battle-shock roll.
  Each unit slams each time it fights (no army-wide once per phase), and only when the hammer is the weapon used. On
  every Gravity Hammer and the Fist of Rukt.
- **Conversion Beam 30"** (undefined) is Conversion (revision 40): against a unit that is not within half range of
  the weapon, an unmodified hit roll of 4+ is a critical hit (the reverse of Rapid Fire). Revision 30 used 12" from
  the bearer instead. In the army rules and linked on every Particle Beam Rifle.

## Rebuild and check

```sh
python3 homebrew/covenant_build.py --source homebrew/covenant-source --system 'Warhammer 40,000.json' \
  --output 'Xenos - Covenant (Homebrew).json'
python3 homebrew/covenant_validate.py --source homebrew/covenant-source --catalogue 'Xenos - Covenant (Homebrew).json'
```

The source JSON was extracted from the codex PDF with the scripts in `homebrew/covenant-tools/`
(`extract_pages.py` and `extract_dets.py` read the PDF, `parse_datasheets.py` and `parse_dets.py` structure it,
`finalize.py` writes the source files). The PDF itself is not kept in the repository.
