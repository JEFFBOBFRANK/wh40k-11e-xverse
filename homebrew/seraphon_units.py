"""Model and wargear layout for every Seraphon datasheet (Seraphon for 40K 11e homebrew, Dec 1 2026).

The rules give wargear options as prose; this table turns them into New Recruit models and choices.
Weapon, wargear and psychic ability names must match seraphon-source/datasheets.json. A weapon printed as two
profiles ("Ancient maul – strike" and "– sweep") is named by its base name ("Ancient maul").

S(fixed, choices)  a one-model datasheet: fixed weapons/wargear, plus choice groups. fixed=None takes every weapon
                   on the datasheet.
U(models, ...)     a unit of several models. Legal sizes and prices come from the datasheet's points; `by` names the
                   model types that count for the size (default: every model). unit_options are optional items one
                   model carries for the unit, as (item, model type that can carry it or None for any model): the
                   item is ticked on the unit and its bearer picked, as the Skaven optional wargear; unit_choices are picks for the whole unit (Ward-device);
                   unit_gear names wargear every model has, shown as unit abilities (Jade shields). ratio=(a, b, n)
                   makes the unit have n model a for each model b (2 Skink Handlers for each Salamander).
M(name, count, fixed, variants, choices, profile)
                   a model type: count is (min, max). A (1, 1) model with choices is picked like a character (an Alpha).
                   profile names the datasheet's statline to use (Salamander, Skink Handler).
V(name, fixed, per, count, key)
                   a model type with other weapons, beside the plain model: up to `count` for every `per` models in the
                   unit; count alone is a flat limit; neither is any number. Types with the same key share a limit.
C(label, options, minimum, maximum, costs)
                   a choice group. Options are "A + B" strings; "Label = A + B" names a package by its label.
exclude=[(option, [options])]: the first option cannot be taken with any of the others.
inv={option: value}: taking the option sets the model's invulnerable save (a Sunstone great-axe replaces the jade
                   shield); a Star-buckler's 4+ is read from its wargear text. An option set to "-" also hides the
                   unit_gear abilities that give an invulnerable save once any model in the unit takes it.
same=(option, option): every model in the unit takes the same one of these weapons ("All models in this unit can
                   replace..."): a unit with both is an error.
keyword={option: KEYWORD}: taking the option gives the unit a keyword (Ley anchor: GEOMANTIC).
"""


def S(fixed=None, choices=(), exclude=(), inv=None, keyword=None, lores=False):
    return dict(single=True, fixed=fixed, choices=list(choices), exclude=list(exclude), inv=dict(inv or {}),
                keyword=dict(keyword or {}), lores=lores)


def U(models, by=None, unit_options=(), unit_choices=(), unit_gear=(), ratio=None, exclude=(), inv=None,
      keyword=None, same=()):
    return dict(single=False, models=list(models), by=by, unit_options=list(unit_options),
                unit_choices=list(unit_choices), unit_gear=list(unit_gear), ratio=ratio, exclude=list(exclude),
                inv=dict(inv or {}), keyword=dict(keyword or {}), same=tuple(same))


def M(name, count, fixed, variants=(), choices=(), profile=None, plural=None):
    return dict(name=name, count=count, fixed=list(fixed), variants=list(variants), choices=list(choices),
                profile=profile, plural=plural)


def V(name, fixed, per=None, count=None, key=None):
    return dict(name=name, fixed=list(fixed), per=per, count=count, key=key or name)


def C(label, options, minimum=1, maximum=1, costs=None):
    return dict(label=label, options=list(options), min=minimum, max=maximum, costs=dict(costs or {}))


BUCKLER = "Star-buckler"
OPT_BUCKLER = C("Wargear", [BUCKLER], 0, 1)
JAWS = "Powerful jaws"


def alpha(name, fixed, options=None, label="Alpha weapon"):
    """The unit's Alpha: one model, its own weapon picks."""
    return M(name, (1, 1), fixed, choices=[C(label, options)] if options else [])


UNITS = {
    # ------------------------------------------------------------------ Epic Heroes
    "Lord Kroak": S(),
    "Kroq-Gar on Grymloq": S(),
    "Lord Mazdamundi": S(),
    "Gor-Rok, the Great White Lizard": S(),
    "Nakai the Wanderer": S(["Wanderer's maul", "Crushing jaws"]),
    "Oxyotl": S(),
    "Tehenhauin on Ancient Stegadon": S(),
    "Tiktaq'to on Zwup": S(),
    "Blessed Tetaxi on Ma'toq": S(),

    # ------------------------------------------------------------------ Characters
    # lores=True: the model picks the Lore of the Heavens or the Lore of Beasts (spells in army_rules.md)
    "Slann Mage-Priest": S(["Starbolt", "Azyrite force barrier"], lores=True),
    "Saurus Oldblood": S(["Sunbolt gauntlet", JAWS], [
        C("Melee weapon", ["Suntooth maul (two-handed)", "Sunstone war-axe and star-buckler = Sunstone war-axe + "
                                                         "Star-buckler"])]),
    "Oldblood on Carnosaur": S(["Sunbolt gauntlet", "Carnosaur jaws", "Clawed forelimbs"], [
        C("Rider's weapon", ["Sunstone spear", "Suntooth maul"])]),
    "Saurus Scar-Veteran": S([JAWS], [C("Melee weapon", ["Celestite warblade", "Moonstone glaive (two-handed)"]),
                                      OPT_BUCKLER],
                             exclude=[(BUCKLER, ["Moonstone glaive (two-handed)"])]),
    "Saurus Scar-Veteran on Cold One": S(["Cold One jaws"], [
        C("Melee weapon", ["Celestite war-spear", "Sunstone lance (two-handed)"]), OPT_BUCKLER],
        exclude=[(BUCKLER, ["Sunstone lance (two-handed)"])]),
    "Saurus Sunblood": S([JAWS], [C("Melee weapon", ["Sunstone war-mace", "Celestite warblade"]), OPT_BUCKLER]),
    "Saurus Astrolith Bearer": S(),
    "Kroxigor Poolwarden": S(["Crushing jaws"], [C("Melee weapon", ["Ancient maul", "Moon-hammer (two-handed)"]),
                                                 OPT_BUCKLER],
                             exclude=[(BUCKLER, ["Moon-hammer (two-handed)"])]),
    "Skink Chief": S([], [C("Ranged weapon", ["Sunfire javelins", "Boltspitter", "Dartpipe", BUCKLER]),
                          C("Melee weapon", ["Sunstone mace", "Moonstone club", "Celestite spear"])],
                     exclude=[(BUCKLER, ["Celestite spear"])]),
    "Skink Overseer": S([], [C("Ranged weapon", ["Boltspitter", BUCKLER]),
                             C("Melee weapon", ["Sunstone goad", "Crackwhip", "Shock-prod"])],
                        exclude=[(BUCKLER, ["Shock-prod"])]),
    "Skink Chief on Terradon": S(["Terradon jaws"], [
        C("Ranged weapon", ["Starstrike javelins", "Sunleech bolas", BUCKLER]),
        C("Melee weapon", ["Skyblade", "Celestite lance"])], exclude=[(BUCKLER, ["Celestite lance"])]),
    "Skink Chief on Ripperdactyl": S(["Ripperdactyl beak and claws"], [
        C("Melee weapon", ["Moonstone war-spear", "Celestite warblade"]), C("Wargear", [BUCKLER, "Blot toad"], 0, 1)],
        exclude=[(BUCKLER, ["Moonstone war-spear"])]),
    "Stegadon with Skink Chief": S(["Crew javelins", "Massive horns", "Meteoric war-spear (Chief)"], [
        C("Howdah weapon", ["Skystreak bow", "Sunfire throwers"]),
        C("Chief's ranged weapon", ["Sunfire javelins (Chief)", "Dartpipe (Chief)"])]),
    "Sotekai Venomseer": S(["Venom gaze", "Venomous fangs"], [
        C("Melee weapon", ["Serpent-staff (two-handed)", "Fang-blade and star-buckler = Fang-blade + Star-buckler"])]),
    "Skink Priest": S(["Star-flare"], [
        C("Melee weapon", ["Starstone staff (two-handed)",
                           "Celestite dagger and star-buckler = Celestite dagger + Star-buckler"]),
        ], lores=True),
    "Skink Starseer": S(),
    "Skink Oracle on Troglodon": S(),
    "Temple Guard Oldblood": S(),
    "Albino Scar-Veteran": S([JAWS], [C("Melee weapon", ["Pale celestite warblade", "Moonstone glaive (two-handed)"]),
                                      OPT_BUCKLER],
                             exclude=[(BUCKLER, ["Moonstone glaive (two-handed)"])]),
    "Red Crested Skink Chief": S(),

    # ------------------------------------------------------------------ Battleline
    "Saurus Warriors": U([
        alpha("Saurus Alpha", [JAWS], ["Celestite club", "Celestite spear", "Celestite warblade (Alpha)",
                                       "Sunstone maul (Alpha)"]),
        M("Saurus Warrior", (9, 19), ["Celestite club", JAWS], variants=[
            V("Saurus Warrior with Celestite spear", ["Celestite spear", JAWS]),
            V("Saurus Warrior with Sunstone halberd", ["Sunstone halberd", JAWS], per=10, count=2, key="special")])],
        unit_options=[("Stardrake icon", "Saurus Warrior"), ("War-drum", "Saurus Warrior")], unit_gear=["Jade shields"]),
    "Skink Cohort": U([
        M("Skink Alpha", (1, 1), [], choices=[
            C("Alpha ranged weapon", ["Meteoric javelins", "Dartpipe", "Sunfire javelins (Alpha)"]),
            C("Alpha melee weapon", ["Moonstone club", "Celestite dagger (Alpha)"])]),
        M("Skink", (9, 19), ["Meteoric javelins", "Moonstone club"], variants=[
            V("Skink with Dartpipe", ["Dartpipe", "Moonstone club"]),
            V("Skink with Sunflare", ["Sunflare", "Moonstone club"], per=10, count=2)])],
        unit_options=[("Signal horn", "Skink")], unit_gear=["Celestite shield"]),
    "Sotekai Coil": U([
        alpha("Sotekai Coilmaster", ["Venom-spit", "Lesser venom gaze (Coilmaster)", "Venomous fangs"],
              ["Serpent-spear", "Coil-glaive (Coilmaster)"], label="Coilmaster melee weapon"),
        M("Sotekai", (4, 9), ["Venom-spit", "Serpent-spear", "Venomous fangs"], plural="Sotekai", variants=[
            V("Sotekai with Venom-caster", ["Venom-caster", "Serpent-spear", "Venomous fangs"], per=5, count=1)])],
        unit_options=[("Serpent idol", "Sotekai")]),

    # ------------------------------------------------------------------ Infantry
    "Kroxigor": U([M("Kroxigor", (3, 6), ["Drakebite maul", "Crushing jaws"], plural="Kroxigor", variants=[
        V("Kroxigor with Moon-hammer", ["Moon-hammer (two-handed)", "Crushing jaws"], per=3, count=1)])]),
    "Ancient Kroxigor": U([M("Ancient Kroxigor", (1, 2), ["Ancient moon-hammer", "Crushing jaws"],
                             plural="Ancient Kroxigor")]),
    "Ancient Saurus": U([
        alpha("Ancient Saurus Alpha", [JAWS], ["Ancient celestite blade", "Sunstone great-axe (two-handed)"]),
        M("Ancient Saurus", (4, 9), ["Ancient celestite blade", JAWS], plural="Ancient Saurus", variants=[
            V("Ancient Saurus with Sunstone great-axe", ["Sunstone great-axe (two-handed)", JAWS])])],
        unit_options=[("Ancient icon", None)], unit_gear=["Jade shields"],
        inv={"Sunstone great-axe (two-handed)": "-"},  # the great-axe replaces the blade and jade shield
        same=("Ancient celestite blade", "Sunstone great-axe (two-handed)")),  # all models swap, or none
    "Skink Assassins": U([M("Skink Assassin", (5, 10), ["Venom dart", "Venom blades"])]),
    "Skink Starstrikers": U([
        alpha("Starstriker Alpha", ["Moonstone club"], ["Starstrike launcher", "Sunlance longpipe",
                                                        "Star-sighted launcher (Alpha)"]),
        M("Starstriker", (4, 9), ["Starstrike launcher", "Moonstone club"], variants=[
            V("Starstriker with Sunlance longpipe", ["Sunlance longpipe", "Moonstone club"]),
            V("Starstriker with Sunburst caster", ["Sunburst caster", "Moonstone club"], per=5, count=1)])]),
    "Sotekai Witchbane": U([M("Witchbane", (5, 10), ["Silencing venom", "Witchbane glaive", "Venomous fangs"],
                              plural="Witchbane")]),
    "Tortugon Warcrew": U([
        alpha("Tortugon Warcrew with heavy weapon", ["Crafter's maul"], ["Solar lance-cannon", "Sunburst mortar"],
              label="Heavy weapon"),
        M("Tortugon Warcrew", (2, 2), ["Sunstone repeater", "Crafter's maul"], plural="Tortugon Warcrew")]),
    "Tortugon Wardcrew": U([M("Tortugon Wardcrew", (3, 3), ["Sunstone repeater", "Crafter's maul"],
                              plural="Tortugon Wardcrew")],
                           unit_choices=[C("Ward-device", ["Aegis pylon (Aura)", "Ley anchor", "Spawning font"])],
                           keyword={"Ley anchor": "Geomantic"}),

    # ------------------------------------------------------------------ Mounted
    "Cold One Riders": U([
        alpha("Cold One Alpha", ["Cold One jaws"], ["Celestite blade", "Celestite war-spear",
                                                    "Celestite warblade (Alpha)"]),
        M("Cold One Rider", (2, 5), ["Celestite blade", "Cold One jaws"], variants=[
            V("Cold One Rider with Celestite war-spear", ["Celestite war-spear", "Cold One jaws"])])],
        unit_options=[("Stardrake icon", None)], unit_gear=["Jade shields"]),
    "Aggradon Lancers": U([M("Aggradon Alpha", (1, 1), ["Sunstone lance (Alpha)", "Aggradon jaws"]),
                           M("Aggradon Lancer", (2, 5), ["Sunstone lance", "Aggradon jaws"])]),
    "Terradon Riders": U([
        alpha("Terradon Alpha", ["Skyblade (Alpha)", "Terradon jaws"], ["Starstrike javelins", "Sunleech bolas"],
              label="Alpha ranged weapon"),
        M("Terradon Rider", (2, 5), ["Starstrike javelins", "Terradon jaws"], variants=[
            V("Terradon Rider with Sunleech bolas", ["Sunleech bolas", "Terradon jaws"])])]),
    "Ripperdactyl Riders": U([M("Ripperdactyl Alpha", (1, 1), ["Moonstone war-spear", "Ripperdactyl beak and claws"]),
                              M("Ripperdactyl Rider", (2, 5), ["Moonstone war-spear", "Ripperdactyl beak and claws"])],
                             unit_options=[("Blot toad", None)], unit_gear=["Celestite shields"]),
    "Raptadon Chargers": U([M("Raptadon Alpha", (1, 1), ["Moonstone war-spear", "Raptadon fangs"]),
                            M("Raptadon Charger", (2, 5), ["Moonstone war-spear", "Raptadon fangs"])],
                           unit_gear=["Celestite shields"]),
    "Raptadon Hunters": U([M("Raptadon Alpha", (1, 1), ["Hunting javelins", "Raptadon fangs"]),
                           M("Raptadon Hunter", (2, 5), ["Hunting javelins", "Raptadon fangs"])]),

    # ------------------------------------------------------------------ Beasts
    "Salamander Hunting Pack": U([
        M("Salamander", (1, 3), ["Searing fire-bolt (Salamander)", "Salamander jaws (Salamander)"],
          profile="Salamander"),
        M("Skink Handler", (2, 6), ["Goad-spear (Handler)"], profile="Skink Handler")],
        by=["Salamander"], ratio=("Skink Handler", "Salamander", 2)),
    "Razordon Hunting Pack": U([
        M("Razordon", (1, 3), ["Spike volley (Razordon)", "Razordon jaws (Razordon)"], profile="Razordon"),
        M("Skink Handler", (2, 6), ["Goad-spear (Handler)"], profile="Skink Handler")],
        by=["Razordon"], ratio=("Skink Handler", "Razordon", 2)),
    "Feral Cold Ones": U([M("Feral Cold One", (3, 6), ["Cold One jaws"])]),
    "Ancient Salamander": S(),

    # ------------------------------------------------------------------ Monsters
    "Carnosaur": S(),
    "Ancient Carnosaur": S(),
    "Stegadon": S(),
    "Ancient Stegadon": S(["Crew javelins", "Massive horns", "Thrashing tail"], [
        C("Howdah weapon", ["Skystreak bow", "Sunfire throwers"])]),
    "Engine of the Gods": S(),
    "Bastiladon": S(["Crew javelins", "Bludgeoning tail"], [C("Relic", [
        "Solar Engine = Solar Engine + Solar engine beam", "Ark of Sotek = Ark of Sotek + Ark of Sotek: serpent tide",
        "Revivification Crystal"])]),
    "Tortugon Bastiladon": S(["Sunstone repeaters (crew)", "Bludgeoning tail"], [C("Relic", [
        "Starforge cannon", "Sunstone bastion (Aura)", "Ley-engine"])], keyword={"Ley-engine": "Geomantic"}),
    "Troglodon": S(),
    "Coatl": S(),
    "Pliodon": S(),
    "Pliodon Void-Ferry": S(),
    "Ancient Pliodon": S(),
    "Dread Saurian": S(["Gargantuan jaws", "Thrashing tail"]),
    "Ancient Dread Saurian": S(["Rampart sunfire batteries", "Skystreak ballistae", "Ancient jaws", "Thrashing tail"]),
    "Brontadon": S(),
    "Colossadon": S(),

    # ------------------------------------------------------------------ Vehicles
    "Celestial Temple-Ship": S(),
    "Lunar Temple-Ship": S(),
    "Starborne Temple-Ship": S(),

    # ------------------------------------------------------------------ Sacred Spawnings (up to 25% of the army)
    "Albino Saurus": U([
        M("Albino Alpha", (1, 1), ["Moonstone warblade (Alpha)", JAWS]),
        M("Albino Saurus", (9, 9), ["Pale celestite club", JAWS], plural="Albino Saurus", variants=[
            V("Albino Saurus with Pale celestite spear", ["Pale celestite spear", JAWS])])],
        unit_options=[("Stardrake icon", "Albino Saurus")], unit_gear=["Jade shields"]),
    "Temple Guard": U([M("Temple Guard Alpha", (1, 1), ["Temple halberd (Alpha)", JAWS]),
                       M("Temple Guard", (4, 4), ["Temple halberd", JAWS], plural="Temple Guard")],
                      unit_options=[("Stardrake icon", None)]),
    "Red Crested Skinks": U([M("Red Crested Alpha", (1, 1), ["Sotek war-maul (Alpha)"]),
                             M("Red Crested Skink", (9, 19), ["Sotek war-maul"])]),
    "Chameleon Skinks": U([M("Chameleon Alpha", (1, 1), ["Chameleon dartpipe", "Celestite dagger"]),
                           M("Chameleon Skink", (4, 9), ["Chameleon dartpipe", "Celestite dagger"])]),
    "Sunstalker Chameleon Skinks": U([M("Sunstalker Chameleon Skink", (5, 10),
                                        ["Sunstalker precursor", "Sunstalker blades"])]),
    "Sacred Kroxigor": U([M("Sacred Kroxigor", (3, 6), ["Orb gauntlets", "Crushing jaws"], plural="Sacred Kroxigor")]),
    "Coatl-Kin": U([M("Coatl-Kin", (5, 10), ["Starlight breath", "Feathered fangs"], plural="Coatl-Kin")]),

    # ------------------------------------------------------------------ Blessed Spawnings (detachment only)
    "Blessed Saurus Warriors": U([
        alpha("Blessed Alpha", [JAWS], ["Blessed celestite club", "Blessed celestite spear",
                                        "Celestite warblade (Alpha)", "Sunstone maul (Alpha)"]),
        M("Blessed Saurus", (9, 19), ["Blessed celestite club", JAWS], plural="Blessed Saurus", variants=[
            V("Blessed Saurus with Blessed celestite spear", ["Blessed celestite spear", JAWS]),
            V("Blessed Saurus with Sunstone halberd", ["Sunstone halberd", JAWS], per=10, count=2, key="special")])],
        unit_options=[("Stardrake icon", "Blessed Saurus"), ("War-drum", "Blessed Saurus")],
        unit_gear=["Jade shields"]),
    "Blessed Skink Cohort": U([
        M("Blessed Alpha", (1, 1), [], choices=[
            C("Alpha ranged weapon", ["Meteoric javelins", "Dartpipe", "Sunfire javelins (Alpha)"]),
            C("Alpha melee weapon", ["Moonstone club", "Celestite dagger (Alpha)"])]),
        M("Blessed Skink", (9, 19), ["Meteoric javelins", "Moonstone club"], variants=[
            V("Blessed Skink with Dartpipe", ["Dartpipe", "Moonstone club"]),
            V("Blessed Skink with Sunflare", ["Sunflare", "Moonstone club"], per=10, count=2)])],
        unit_options=[("Signal horn", "Blessed Skink")], unit_gear=["Celestite shield"]),
    "Blessed Kroxigor": U([M("Blessed Kroxigor", (3, 6), ["Blessed drakebite maul", "Crushing jaws"],
                             plural="Blessed Kroxigor", variants=[
        V("Blessed Kroxigor with Moon-hammer", ["Moon-hammer (two-handed)", "Crushing jaws"], per=3, count=1)])]),
}

# A Sacred or Blessed unit uses its own datasheet instead of its original one and takes the original's slot: the
# original and its Sacred and Blessed breeds share one limit on how many the army includes (6 for Battleline, else 3).
SPAWNING_PARENT = {
    "Red Crested Skinks": "Skink Cohort",
    "Red Crested Skink Chief": "Skink Chief",
    "Chameleon Skinks": "Skink Starstrikers",
    "Sunstalker Chameleon Skinks": "Skink Assassins",
    "Albino Saurus": "Saurus Warriors",
    "Temple Guard": "Ancient Saurus",
    "Temple Guard Oldblood": "Saurus Oldblood",
    "Albino Scar-Veteran": "Saurus Scar-Veteran",
    "Sacred Kroxigor": "Kroxigor",
    "Coatl-Kin": "Sotekai Witchbane",
    "Blessed Saurus Warriors": "Saurus Warriors",
    "Blessed Skink Cohort": "Skink Cohort",
    "Blessed Kroxigor": "Kroxigor",
}

# Enhancements and Upgrades whose restriction is not a plain keyword list: {name: eligibility}
# names: datasheet names; all: keywords every eligible unit has; any: one of these keywords; none: excluded keywords.
ENH_ELIGIBLE = {
    "Third Generation": dict(all=["Slann"]),
    "Throne of the Lost Gods": dict(all=["Slann"]),
    "Plaque of Dominion": dict(all=["Slann"]),
    "Overseer's Shock-Goad": dict(names=["Skink Overseer"]),
    "Sun-Crowned Howdah": dict(names=["Stegadon with Skink Chief"]),
    "Starlight Matrix": dict(names=["Celestial Temple-Ship", "Lunar Temple-Ship", "Starborne Temple-Ship"]),
    "Sunclaw Shieldwall": dict(names=["Saurus Warriors", "Albino Saurus"]),
    "Swarm Totem": dict(names=["Skink Cohort"]),
    "Battle-Scarred Hide": dict(names=["Kroxigor", "Sacred Kroxigor", "Ancient Kroxigor"]),
    "Ancient Phalanx": dict(names=["Temple Guard"]),
    "Venom Censers": dict(names=["Sotekai Coil"]),
    "Overcharged Sunstone": dict(names=["Tortugon Warcrew"]),
    "Relic-Keepers": dict(names=["Bastiladon", "Tortugon Bastiladon"]),
    "Veteran Handlers": dict(names=["Salamander Hunting Pack", "Razordon Hunting Pack"]),
    "Pahuax Veterans": dict(names=["Chameleon Skinks"]),
    "Alpha Predator": dict(any=["Carnosaur", "Troglodon"]),
    "Spiked Armour Plates": dict(any=["Stegadon", "Bastiladon", "Brontadon"]),
    "Serpent-Tooth Necklace": dict(any=["Skink", "Sotekai"]),
    "Mark of Sotek": dict(any=["Skink", "Sotekai"]),
    "Ancient Discipline": dict(all=["Saurus"], none=["Monster"]),  # needs Unyielding Cohort, which the Carnosaur lacks
}

# Changes shown on the datasheet while an Enhancement or Upgrade is taken (EFFECTS_ENH) or while a detachment is in the
# army (EFFECTS_DET), as the Skaven catalogue's stat effects. Only unconditional effects; "while...", "in a turn in
# which..." and once-per-battle effects stay in the rules text. An effect is one of:
#   (profile type, characteristic, change[, which])  a number adds to it (AP: improves it); a string sets it, or is
#        appended to Keywords; InSv "improve" improves it by 1 to at most 4+ (5+ if none), "improve-only" the same but
#        never adds one. which: a profile name, "A|B" names, "has:jaws" (name contains), "kw:Psychic" (weapon keyword).
#   ("keyword", KEYWORD)       the unit gains the keyword
#   ("ability", "Rule N")      the unit gains a core ability (game system rule, with its printed value)
#   ("text", name, text)       the unit gains an ability with that text
#   ("hide", "Damaged")        the unit's abilities starting with that name are hidden (ignored)
PSYCHIC = "kw:Psychic"
EFFECTS_ENH = {
    "Spawned Veterans": [("Unit", "OC", 1)],
    "Glyph-Scribe": [("keyword", "Astromancer")],
    "Mantle of the Deep Pools": [("Unit", "W", 2), ("Unit", "InSv", "4+")],
    "Jaws of the Abyss": [("Melee Weapons", "A", 2, "Crushing jaws"), ("Melee Weapons", "D", "3", "Crushing jaws")],
    "Throne of the Lost Gods": [("Unit", "W", 4), ("Unit", "T", 1)],
    "Fang of Sotek": [("Ranged Weapons", "D", 1, PSYCHIC), ("Melee Weapons", "D", 1, PSYCHIC),
                      ("Ranged Weapons", "Keywords", "Anti-Psyker 2+", PSYCHIC),
                      ("Melee Weapons", "Keywords", "Anti-Psyker 2+", PSYCHIC)],
    "Starforged Shells": [("Unit", "InSv", "4+")],
    "Overcharged Sunstone": [("Ranged Weapons", "D", 1, "Solar lance-cannon|Sunburst mortar"),
                             ("Ranged Weapons", "Keywords", "Hazardous", "Solar lance-cannon|Sunburst mortar")],
    "Relic-Keepers": [("Ranged Weapons", "Range", 6)],
    "Fang-Studded Bridle": [("Melee Weapons", "A", 1, "Carnosaur jaws"),
                            ("Melee Weapons", "Keywords", "Sustained Hits 1", "Carnosaur jaws")],
    "Scent-Gland Totem": [("Ranged Weapons", "Range", 6, "Noxious spittle"),
                          ("Ranged Weapons", "Keywords", "Ignores Cover", "Noxious spittle")],
    "Alpha Predator": [("Melee Weapons", "D", 1, "has:jaws")],
    "Sunstone Battle-Howdah": [("Ranged Weapons", "Range", 6), ("Ranged Weapons", "Keywords", "Ignores Cover")],
    "Sun-Crowned Howdah": [("Unit", "W", 4)],
    "Titan's Hide": [("Unit", "InSv", "improve")],
    "Ley-Warden Cohort": [("keyword", "Geomantic")],
    "Sunstone Diadem": [("Unit", "W", 1), ("Unit", "InSv", "4+")],
    "Sunstone Howdah": [("Unit", "InSv", "improve-only")],
    "Bloodline of Grymloq": [("Melee Weapons", "A", 1, "has:jaws"), ("Melee Weapons", "D", 1, "has:jaws")],
    "Serpent-Tooth Necklace": [("Melee Weapons", "A", 1), ("Melee Weapons", "AP", 1)],
    "Mark of Sotek": [("ability", "Feel No Pain 6+")],
    "Eye of the Storm": [("ability", "Stealth")],
    "Sky-Talon Harness": [("Melee Weapons", "A", 1, "Terradon jaws|Ripperdactyl beak and claws"),
                          ("Melee Weapons", "D", 1, "Terradon jaws|Ripperdactyl beak and claws")],
    "Ghost-Scale Cloak": [("ability", "Infiltrators"), ("ability", "Stealth")],
    "Pahuax Veterans": [("Ranged Weapons", "Keywords", "Sustained Hits 1")],
}
# {detachment: [(which units, effects)]}; which units: all / any keywords, or names
EFFECTS_DET = {
    "Sunclaw Temple-Host": [(dict(all=["Saurus"]), [("Melee Weapons", "A", 1, "kw:Extra Attacks"),
                                                    ("Melee Weapons", "AP", 1, "kw:Extra Attacks")])],
    "Shadowstrike Temple-Host": [(dict(all=["Skink", "Infantry"]), [("Ranged Weapons", "Keywords", "Lethal Hits"),
                                                                    ("ability", 'Scouts 6"')])],
    "Warspawned Host": [(dict(all=["Kroxigor"]), [("Melee Weapons", "Keywords", "Sustained Hits 1")])],
    "Starborne Host": [(dict(any=["Infantry", "Mounted"]), [("ability", "Deep Strike")])],
    "Firelance Starhost": [(dict(any=["Mounted", "Beast"]), [("Unit", "M", 2)])],
    # Spawn-Kin Cohort: Kroxigor carry Skinks on their datasheets (revision 17); its rule is conditional text.
    "Sacred Host": [(dict(all=["Sacred"]), [("Unit", "OC", 1)])],
    "Living Fortresses": [(dict(any=["Stegadon", "Bastiladon", "Brontadon"]), [("Unit", "OC", 3)])],
    "Ancient Behemoths": [(dict(all=["Monster"], any=["Ancient", "Titanic"]), [
        ("keyword", "Geomantic"),
        ("text", "Ancient Resilience", "This model has Feel No Pain 6+, or Feel No Pain 5+ against mortal wounds.")])],
    "Itza": [(dict(all=["Saurus", "Character"]), [("Melee Weapons", "A", 1)])],
    "Last Defenders": [(dict(all=["Monster", "Character"]), [("hide", "Damaged")])],
    "Cult of Sotek": [(dict(all=["Character"], any=["Skink", "Sotekai"]), [("Melee Weapons", "Keywords", "Lethal Hits")])],
    "Tlaqua": [(dict(all=["Mounted", "Skink", "Character"]), [("Unit", "M", 2)])],
    "Ghosts of Pahuax": [(dict(all=["Chameleon"]), [("Ranged Weapons", "S", 1)])],
    "Defenders of the Great Plan": [(dict(all=["Kroxigor", "Character"]), [("Unit", "W", 2)])],
}

# Points steps, as the Covenant and Skaven catalogues: from the given copy of a datasheet on, that copy costs more.
# About 10% of the smallest unit's price, rounded to 5 (Characters: +5 up to 60 pts, +10 up to 150, +20 above);
# Battleline from the 4th copy. TITANIC units, and other MONSTER and VEHICLE units of 200+ pts, from the 2nd copy
# (+25 up to 399 pts, +30 up to 499, +50 above). Epic Heroes none. A Sacred or Blessed breed counts the units
# already in its datasheet slot (its original and the original's other breeds) as earlier copies.
REPEAT_COST = {
    "Slann Mage-Priest": (20, 3),
    "Saurus Oldblood": (10, 3),
    "Oldblood on Carnosaur": (20, 3),
    "Saurus Scar-Veteran": (10, 3),
    "Saurus Scar-Veteran on Cold One": (10, 3),
    "Saurus Sunblood": (10, 3),
    "Saurus Astrolith Bearer": (10, 3),
    "Kroxigor Poolwarden": (10, 3),
    "Skink Chief": (5, 3),
    "Skink Overseer": (5, 3),
    "Skink Chief on Terradon": (10, 3),
    "Skink Chief on Ripperdactyl": (10, 3),
    "Stegadon with Skink Chief": (20, 3),
    "Sotekai Venomseer": (10, 3),
    "Saurus Warriors": (10, 4),
    "Skink Cohort": (5, 4),
    "Sotekai Coil": (5, 4),
    "Kroxigor": (10, 3),
    "Ancient Kroxigor": (10, 3),
    "Ancient Saurus": (10, 3),
    "Skink Assassins": (10, 3),
    "Skink Starstrikers": (5, 3),
    "Sotekai Witchbane": (5, 3),
    "Tortugon Warcrew": (10, 3),
    "Tortugon Wardcrew": (10, 3),
    "Cold One Riders": (10, 3),
    "Aggradon Lancers": (10, 3),
    "Terradon Riders": (5, 3),
    "Ripperdactyl Riders": (10, 3),
    "Raptadon Chargers": (10, 3),
    "Raptadon Hunters": (10, 3),
    "Salamander Hunting Pack": (5, 3),
    "Razordon Hunting Pack": (5, 3),
    "Feral Cold Ones": (5, 3),
    "Ancient Salamander": (10, 3),
    "Skink Priest": (5, 3),
    "Skink Starseer": (10, 3),
    "Skink Oracle on Troglodon": (20, 3),
    "Carnosaur": (20, 3),
    "Ancient Carnosaur": (25, 2),
    "Stegadon": (15, 3),
    "Ancient Stegadon": (25, 2),
    "Engine of the Gods": (25, 2),
    "Bastiladon": (20, 3),
    "Tortugon Bastiladon": (25, 2),
    "Troglodon": (15, 3),
    "Coatl": (15, 3),
    "Pliodon": (15, 3),
    "Pliodon Void-Ferry": (15, 3),
    "Ancient Pliodon": (25, 2),
    "Dread Saurian": (30, 2),
    "Ancient Dread Saurian": (50, 2),
    "Brontadon": (25, 2),
    "Colossadon": (50, 2),
    "Celestial Temple-Ship": (50, 2),
    "Lunar Temple-Ship": (25, 2),
    "Starborne Temple-Ship": (50, 2),
    "Albino Saurus": (15, 4),
    "Temple Guard": (20, 3),
    "Temple Guard Oldblood": (10, 3),
    "Albino Scar-Veteran": (10, 3),
    "Red Crested Skinks": (10, 4),
    "Red Crested Skink Chief": (10, 3),
    "Chameleon Skinks": (10, 3),
    "Sunstalker Chameleon Skinks": (10, 3),
    "Sacred Kroxigor": (15, 3),
    "Coatl-Kin": (10, 3),
    "Blessed Saurus Warriors": (15, 3),
    "Blessed Skink Cohort": (10, 3),
    "Blessed Kroxigor": (15, 3),
}
