---
id: daredevil-proximity
title_en: Daredevil Proximity
section: features/passive
source_url: https://bg3.wiki/wiki/Daredevil_Proximity
source_revision: 433204
source_lastmod: '2026-11-28T13:25:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
- Toggleable passive features
uids:
- MAG_ClosQuarterRangedSpell_Passive
properties:
  _: Toggleable
---

# Daredevil Proximity

**Daredevil Proximity** is a toggleable passive feature that allows the user to make ranged spell attack rolls without [disadvantage](https://bg3.wiki/wiki/Disadvantage) even when adjacent to an enemy.

## Description

Your [Ranged Spell Attacks](https://bg3.wiki/wiki/Spell_Attack) are made as melee spell attacks when you are adjacent to a hostile creature. This effect can be toggled off.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`MAG_ClosQuarterRangedSpell_Passive`

Property flags: IsToggled, Temporary, ToggledDefaultOn

Enabled context: `OnCreate`, `OnStatusApplied`, `OnStatusRemoved`

Toggle off context: `OnCastResolved`

## Condition: Daredevil Proximity

**[Daredevil Proximity](https://bg3.wiki/wiki/Daredevil_Proximity_(condition))**

- Your [Ranged Spell Attacks](https://bg3.wiki/wiki/Spell_Attack) are made as melee spell attacks when you are adjacent to a hostile creature.

## How to learn

Granted by the equipment:

- [Daredevil Gloves](https://bg3.wiki/wiki/Daredevil_Gloves)

## Notes

- Daredevil Proximity is toggleable only while the wearer is [Threatened](https://bg3.wiki/wiki/Threatened).
