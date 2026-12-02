---
id: arcane-vivaciousness
title_en: Arcane Vivaciousness
section: features/passive
source_url: https://bg3.wiki/wiki/Arcane_Vivaciousness
source_revision: 432072
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_CQCaster_TempHPAfterCast_Cloak_Passive
---

# Arcane Vivaciousness

**Arcane Vivaciousness** is a passive feature that grants the wearer temporary health while casting spells in melee range.

## Description

You gain 8 [temporary hit points](../../core-rules/hit-points.md) after casting a [spell](../../spells/spells.md) while in melee.

Can only have temporary hit points from one source.

## Technical details

UID

`MAG_CQCaster_TempHPAfterCast_Cloak_Passive`

Stats functor context: `OnAttack`

## Condition: Temporary Hit Points (8)

**[Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points_(8))**

- Kept from death's door by a brief magical boost. Gained 8 [temporary hit points](../../core-rules/hit-points.md).

## How to learn

Granted by the equipment:

- [Vivacious Cloak](../../equipment/cloaks/vivacious-cloak.md)

## Notes

- Spells with attack rolls or saving throws will trigger Arcane Vivaciousness if they miss/fail.
- *In melee* means that the wearer must be in range of a melee enemy and under the [Threatened](../../conditions/threatened.md) condition. Enemies wielding ranged weapons do not impose this condition and thus do not trigger Arcane Vivaciousness.
