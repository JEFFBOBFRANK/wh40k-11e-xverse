# Needler overhaul (built in revision 73)

Built in revision 73 with option C, the model's own BS, an 18" Needler and the 36" Needle Rifle (the answers to
Part 3). Revision 74 keeps [ANTI-INFANTRY 2+] on every needle weapon and moves Supercombine to critical hits (each
critical hit adds 1 mortal wound, whether or not it wounds). One Needler at BS 3+ then averages 1.77 damage on 5
Marines (Plasma Rifle 0.90) and 1.03 on a T10 vehicle (0.44); with [ANTI-INFANTRY 4+] it would be 1.37 and 1.01. The rest of this page is the proposal as it was written.

Status before revision 73: Supercombine was dropped in revision 60. Every Needler-family weapon still has its codex profile: S1, AP0,
[ANTI-INFANTRY 2+] and [SUSTAINED HITS 3-4]. That profile is about 1.7 times a Plasma Rifle against infantry and does
almost nothing to vehicles, and the Heavy Needler on an 80pt Raider-Skiff kills more Marines than a pair of Twin
Plasma Repeaters three times over.

Goals, from Halo: needles home in on their target, each needle is weak on its own, and enough needles detonate in a
supercombine explosion that hurts anything. In 40k terms: a free Needler swap should be worth about as much as a
free Plasma Rifle swap, the payoff comes from Supercombine rather than from Sustained Hits, and detonations should
work against vehicles too.

## Part 1: Supercombine options

All options use the same proposed base Needler: **18" A5 S3 AP0 D1 [ASSAULT] [IGNORES COVER] [SUPERCOMBINE]**, at
the model's own BS (homing is the [IGNORES COVER]; no +1 BS, no Anti-Infantry, no Sustained Hits).

**A. Threshold burst.** After this unit has shot, if it scored 5 or more hits against the same target with
[SUPERCOMBINE] weapons, that target suffers D3 mortal wounds (once per target per phase).

**B. Needle markers.** Each hit by a [SUPERCOMBINE] weapon puts a needle marker on the target unit. At the end of the
phase, each unit with 6 or more needle markers suffers D6 mortal wounds, then all needle markers are removed. Needles
from different units add up, as in Halo.

**C. Detonation on a 6 (recommended).** Each time an attack made with a [SUPERCOMBINE] weapon scores a critical
wound, the target suffers 1 mortal wound in addition to the attack's normal damage.

**E. Counted needles.** After this unit has shot, for every 4 hits it scored against the same target with
[SUPERCOMBINE] weapons, that target suffers 1 mortal wound. (The old rule counted every 3 hits.)

Average damage from 20,000 simulated volleys (no cover, no re-rolls, no Doctrines):

| Shooters | Rule | 5 Marines (T4 3+ W2) | 10 Guardsmen (T3 5+) | Vehicle (T10 3+ W12) |
|---|---|---|---|---|
| 1 Needler, BS 3+ | Today's profile | 1.49 | 2.96 | 0.30 |
| | A | 0.64 | 1.36 | 0.45 |
| | B | 0.36 | 1.10 | 0.18 |
| | **C** | **0.93** | **1.66** | **0.74** |
| | E (every 4) | 0.83 | 1.58 | 0.65 |
| | *Plasma Rifle, BS 3+* | *0.89* | *1.67* | *0.45* |
| 2 Needlers, BS 3+ (Ultra, T'vaoan) | Today's profile | 2.98 | 5.74 | 0.60 |
| | A | 2.60 | 4.07 | 2.22 |
| | B | 3.49 | 4.94 | 3.12 |
| | **C** | **1.86** | **3.34** | **1.49** |
| | E (every 4) | 2.03 | 3.49 | 1.65 |
| 4 Needlers, BS 4+ (20 Grunts) | Today's profile | 5.12 | 8.43 | 1.04 |
| | A | 3.09 | 5.32 | 2.54 |
| | B | 4.51 | 6.65 | 3.99 |
| | **C** | **2.78** | **4.99** | **2.21** |
| | E (every 4) | 3.23 | 5.47 | 2.69 |
| | *4 Plasma Rifles, BS 4+* | *2.68* | *4.99* | *1.33* |

What each option plays like:

- **A** and **B** are all-or-nothing. A lone Needler (a Sangheili Minor, an Auxiliary) almost never sets them off, and
  two or more spike hard. B is the most Halo-like (any unit's needles add up) but needs markers on the table.
- **C** needs no counting: the wound roll already tells you. Per gun it matches a Plasma Rifle against infantry and
  beats it against vehicles, so the Needler/Plasma choice becomes "anti-everything trickle" against "armour-piercing".
- **E (every 4)** keeps the counting feel of the old rule at about the same strength as C. Counting is per unit, per
  target, after the hit rolls.

**Recommendation: C.** It is the simplest, it scales evenly from one Needler to twenty, and it gives needles the
Halo payoff against big targets without Sustained Hits doing the work.

## Part 2: the Needler family under option C

| Weapon | Today | Proposed |
|---|---|---|
| Needler | 14" A4, S1 AP0 D1, [ANTI-INFANTRY 2+], [SUSTAINED HITS 4]; BS 1 better than the model (not Unggoy) | 18" A5, S3 AP0 D1, [ASSAULT], [IGNORES COVER], [SUPERCOMBINE]; the model's own BS |
| 2 Needlers (Ultra, T'vaoan) | A8 | A10, as above |
| Pirate's Needler (Corsair-Talon) | 14" A5 BS2+ | 18" A6 BS2+, S3 AP-1 D1, as above |
| Needle Rifle (+10) | 60" A3 BS2+, S1 AP0 D2, [ANTI-INFANTRY 2+], [PRECISION], [SUSTAINED HITS 3] | 36" A3, S4 AP-1 D2, [PRECISION], [SUPERCOMBINE] (Headtaker A4) |
| Heavy Needler (Raider-Skiff) | 28" A8 BS4+, S1 AP-1 D2, [ANTI-INFANTRY 2+], [SUSTAINED HITS 4] | 24" A10, S4 AP-1 D1, [IGNORES COVER], [SUPERCOMBINE] |
| Heavy Needle Cannon (Goblin) | 28" A8 BS2+, as the Heavy Needler | 30" A10 BS2+, S4 AP-1 D1, [IGNORES COVER], [SUPERCOMBINE] |

The Vampire's Heavy Needle Cannon (S8, [ANTI-FLY 2+], [DEVASTATING WOUNDS]) is a different weapon and stays as it is.

Checks against the guns they compete with (option C, average damage on 5 Marines / on a T10 vehicle):

- Needle Rifle 1.60 / 0.83, between the Covenant Carbine and the Stalker Rifle (2.32 / 0.92), fair for +10 points.
  Today's Needle Rifle: 2.22 / 0.43.
- Heavy Needler 2.08 / 1.25, level with the Skiff's free Twin Plasma Repeaters (2.23 / 1.34). Today's: 6.60 / 1.55.

Units affected: Warrior Cadre (Minor), Sangheili Ultra and Auxiliary, Yig-Yar Marauders, Corsairs, Marksmen, Talon,
Corsair-Talon, Headtaker and Auxiliary, T'vaoan Skirmishers and Auxiliary, Grunt Cadre, Unggoy Ultra and Auxiliary,
Yanme'e Major, Strike Swarm, Hive Leader and Auxiliary, Raider-Skiff, Goblin Battlesuit.

## Part 3: decisions for you

1. Supercombine option: C (recommended), E at every 4 hits, A, or B.
2. Needler accuracy: the model's own BS (recommended, fixes the Unggoy odd one out), or keep the +1.
3. Range: 18" (recommended, past the Plasma Rifle's 15" so the choice is range against punch) or keep 14".
4. Whether the Needle Rifle keeps 60" (sniper) or drops to 36" (marksman) as above.
