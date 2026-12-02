---
id: undead-ward
title_en: Undead Ward
section: features/passive
source_url: https://bg3.wiki/wiki/Undead_Ward
source_revision: 433390
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Myrkulites_CircletOfMyrkul_Circlet_Passive
---

# Undead Ward

**Undead Ward** is a passive feature that makes the wearer's allied undead resistant to physical damage.

## Description

Allied [undead](../../races/undead.md) within 6 m (20 ft) are [Resistant](../../core-rules/resistances.md) to [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), [Slashing](../../core-rules/damage-types/slashing.md), and [Piercing](../../core-rules/damage-types/piercing.md) damage.*[See: Bugs]*

## Technical details

UID

`MAG_Myrkulites_CircletOfMyrkul_Circlet_Passive`

Stats functor context: `OnDamaged`, `OnStatusApplied`

## Condition: Undead Ward Aura

**[Undead Ward Aura](https://bg3.wiki/wiki/Undead_Ward_Aura)**

- Allied undead within 9 m (30 ft) are [Resistant](../../core-rules/resistances.md) to [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), [Slashing](../../core-rules/damage-types/slashing.md), and [Piercing](../../core-rules/damage-types/piercing.md) damage.*[[See: Bugs](https://bg3.wiki/wiki/Undead_Ward_Aura#Bugs)]*

## How to learn

Granted by the equipment:

- [Circle of Bones](../../equipment/headwear/circle-of-bones.md)

## Notes

- The Undead Ward feature does not apply to [Astarion](../../creatures/astarion.md) but does apply to another [vampire](../../races/vampire.md) if one is in the party, even though they do not have the [Undead](../../races/undead.md) tag.

## Bugs

- Though it is not stated in the tooltip, Undead Ward applies to summoned [fiends](../../races/fiend.md), such as [Shovel](../../creatures/shovel-familiar.md), [Cambion (Planar Ally)](https://bg3.wiki/wiki/Cambion_(Planar_Ally)), and [Conjured Imp](https://bg3.wiki/wiki/Conjured_Imp).
- Though Undead Ward states it has a radius of 6 m (20 ft), it actually has a radius of 9 m (30 ft).
