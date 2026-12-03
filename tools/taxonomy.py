"""Map a wiki page (title + categories) to a local section folder.

Rules are checked in order; the first match wins. Sections are English
folder paths under data/<lang>/. Pages matching nothing go to "unsorted" so
they are easy to find and add rules for (see tools/report.py).
"""
from __future__ import annotations

import re

CLASSES = ["Barbarian", "Bard", "Cleric", "Druid", "Fighter", "Monk", "Paladin",
           "Ranger", "Rogue", "Sorcerer", "Warlock", "Wizard"]

# Hub/overview pages pinned to a section regardless of their categories.
TITLE_OVERRIDES = {
    "Gameplay_mechanics": "core-rules",
    "D&D_5e_rule_changes": "core-rules",
    "Conditions": "core-rules",
    "Damage_mechanics": "core-rules",
    "Illithid_powers": "features/illithid-powers",
    "Skills": "core-rules/skills",
    "Resources": "core-rules",
    "Spells": "spells",
    "List_of_all_spells": "spells",
    "Classes": "classes",
    "Races": "races",
    "Backgrounds": "backgrounds",
    "Feats": "feats",
    "Origins": "character-creation",
    "Character_creation": "character-creation",
    "Abilities": "core-rules",
    "Weapons": "equipment/weapons",
    "Armour": "equipment/armour",
    "Clothing": "equipment/armour",
    "Cloaks": "equipment/cloaks",
    "Amulets": "equipment/amulets",
    "Gloves_(Equipment)": "equipment/handwear",
    "Items": "items",
    "Equipment": "equipment",
    **{c: "classes" for c in CLASSES},
    # uncategorised pages
    "Crime": "core-rules",
    "Time-sensitive_activities": "quests",
    "Dread_Hollow": "locations",
    "Ebonlake_Grotto": "locations",
    "Upper_City_Gate_Checkpoint": "locations",
    "Credits": "meta",
    "Community_Creator_Corner": "meta",
    "Options": "meta",
    "Patch_5_Undocumented_Changes": "meta",
}

# (section, list of category regexes) — first rule with any matching category wins.
RULES: list[tuple[str, list[str]]] = [
    ("spells/level-0", [r"^Cantrips$", r"^Level 0 [Ss]pells$"]),
    *[(f"spells/level-{n}", [rf"^Level {n} [Ss]pells$"]) for n in range(1, 10)],
    ("spells/other", [r"^Spells$"]),
    ("classes/subclasses", [r"^Subclasses$", r"^(Barbarian|Bard|Cleric|Druid|Fighter|Monk|"
                            r"Paladin|Ranger|Rogue|Sorcerer|Warlock|Wizard) subclasses$"]),
    ("feats", [r"^Feats$"]),
    ("conditions/technical", [r"^Status properties$", r"^Status groups$"]),
    ("equipment/weapon-properties", [r"^Weapon Property$", r"^Weapon properties$"]),
    ("core-rules/damage-types", [r"^Damage type pages$"]),
    ("races", [r"^Races$", r"^Subraces$", r"^Playable races$"]),
    ("backgrounds", [r"^Backgrounds$"]),
    ("conditions", [r"^Conditions$"]),
    ("features/illithid-powers", [r"^Illithid Powers$", r"^Illithid powers$"]),
    ("features/passive", [r"^Passive features$"]),
    ("features/actions", [r"^Class actions$", r"^Actions$", r"^Bonus actions$",
                          r"^Reactions$", r"^Weapon actions$", r"^Common actions$"]),
    ("features/other", [r"^Class features$", r"^Racial features$"]),
    ("equipment/weapons", [r"^Weapons$", r"^(Simple|Martial) weapons$",
                           r"^(Common|Uncommon|Rare|Very rare|Legendary|Story) weapons$"]),
    ("equipment/shields", [r"^Shields$"]),
    ("equipment/armour", [r"^(Light|Medium|Heavy) [Aa]rmour$", r"^Armour$", r"^Clothing$",
                          r"^Body armour$"]),
    ("equipment/headwear", [r"^Helmets$", r"^Headwear$", r"^Hats$", r"^Circlets$"]),
    ("equipment/cloaks", [r"^Cloaks$"]),
    ("equipment/handwear", [r"^Gloves$", r"^Gauntlets$", r"^Bracers$", r"^Handwear$"]),
    ("equipment/footwear", [r"^Boots$", r"^Footwear$"]),
    ("equipment/amulets", [r"^Amulets$", r"^Necklaces$"]),
    ("equipment/rings", [r"^Rings$"]),
    ("equipment/sets", [r"^Equipment sets$"]),
    ("equipment/other", [r"^Equipment$", r"^Instruments$", r"^Musical instruments$"]),
    ("items/consumables", [r"^Consumables$", r"^Potions$", r"^Elixirs$", r"^Scrolls$",
                           r"^Arrows$", r"^Grenades$", r"^Coatings$", r"^Throwables$",
                           r"^Food$", r"^Drinks$", r"^Camp supplies$"]),
    ("items/books", [r"^Books$", r"^Notes$", r"^Letters$"]),
    ("items/other", [r"^Items$", r"^Common items$", r"^Story items$",
                     r"^Miscellaneous items$", r"^Keys$", r"^Alchemical ingredients$",
                     r"^Valuables$"]),
    ("creatures", [r"^Creatures$", r"^Bestiary$", r"^Creature pages with", r"(Beasts|Monstrosities|Undead|Fiends|"
                   r"Humanoids|Aberrations|Constructs|Celestials|Dragons|Elementals|Fey|"
                   r"Giants|Oozes|Plants)$"]),
    ("characters/banter", [r"^Banter subpages$"]),
    ("characters", [r"^Characters$", r"^Companions$", r"^Non-player characters$",
                    r"^NPCs$", r"^Camp followers$"]),
    ("quests", [r"^Quests$", r"^(Act One|Act Two|Act Three|Prologue|Epilogue) [Qq]uests$",
                r"^Companion quests$"]),
    ("locations", [r"^Locations$", r"^Regions$", r"Locations$"]),
    ("core-rules/abilities", [r"^Ability Scores$"]),
    ("core-rules/skills", [r"^Skills$"]),
    ("core-rules/surfaces", [r"^Surfaces$", r"^Clouds$"]),
    ("core-rules", [r"^Gameplay mechanics$", r"^D&D PnP Ruleset Changes$",
                    r"^Ability Scores$", r"^Resources$", r"^Character creation$",
                    r"^Spellcasting$", r"^Statistics$", r"^Skills$", r"^Damage types$"]),
    ("lists", [r"^Lists$", r"^Lists of ", r"lists$"]),
    ("lore/deities", [r"^Gods$", r"^Deities$"]),
    ("lore", [r"^Lore$", r"^Factions$", r"^Organisations$"]),
    ("quests/acts", [r"^Acts$", r"^Inspiration subpages$"]),
    ("meta", [r"^Game content$", r"^Larian$", r"^Legacy$", r"^Achievements$",
              r"^Cut content subpages$", r"^Transcripts$"]),
    ("disambiguation", [r"^Disambiguation pages$"]),
    ("world", [r"^Environmental objects$", r"^Containers$", r"^Dialogue$",
               r"^Party interactions$", r"^Approval system$", r"^Camp Events"]),
    # Leftovers. Checked last, so pages already sorted above never move.
    ("characters/subpages", [r"^(Approval|Disapproval|Romance|Location Remarks|Cinematics) subpages$"]),
    ("characters", [r"^Mentioned characters$", r"^Authors$"]),
    ("spells/areas", [r"^Summoned areas$", r"^Areas$"]),
    ("features/honour-mode", [r"^Honour mode$"]),
    ("features/tables", [r"^Wild Shape tables$", r"^Attribute tables$"]),
    ("features/other", [r"^Feature pages with unknown type$"]),
    ("spells/technical", [r"^Spell flags$"]),
    ("items/dyes", [r"^Dyes$"]),
    ("items/tables", [r"[Dd]rop tables$", r"^Vendor tables$", r"^Subtables$", r"supply tables$",
                      r"^Valuables tables$", r"^Ingame Item Categories$"]),
    ("equipment/other", [r"^Musical Instruments$"]),
    ("items/other", [r"^(Rare|Uncommon|Very rare|Legendary) items$", r"^Misc items$",
                     r"^Item pages with galleries$"]),
    ("locations", [r"^Combat subpages$"]),
    ("lore", [r"^Nonexistence$", r"^Easter Eggs$", r"^Divinity references$"]),
    ("meta", [r"^Subpages$"]),
]

_COMPILED = [(sec, [re.compile(p) for p in pats]) for sec, pats in RULES]


def assign(title: str, categories: list[str] | None) -> str:
    if title in TITLE_OVERRIDES:
        return TITLE_OVERRIDES[title]
    cats = categories or []
    if title.endswith("_(feat)"):
        return "feats"
    if title.endswith("_(weapon_property)"):
        return "equipment/weapon-properties"
    if title.endswith("_(status_group)"):
        return "conditions/technical"
    if "/" in title and title.split("/", 1)[1].startswith("List_("):
        return "lists"
    if title.startswith("List_of_"):
        # Spell lists stay with spells; others go to lists/
        if any(c in ("Lists of spells", "Spell-related lists") for c in cats):
            return "spells/lists"
        return "lists"
    for sec, pats in _COMPILED:
        if any(p.search(c) for c in cats for p in pats):
            return sec
    return "unsorted"
