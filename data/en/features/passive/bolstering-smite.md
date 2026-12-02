---
id: bolstering-smite
title_en: Bolstering Smite
section: features/passive
source_url: https://bg3.wiki/wiki/Bolstering_Smite
source_revision: 432129
source_lastmod: '2026-11-28T13:24:39Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Paladin_SmiteSpellsSupport_Helmet_Passive
---

# Bolstering Smite

**Bolstering Smite** is a passive feature that gives the wearer temporary hit points when they inflict a condition with a smite.

## Description

When you apply a condition with one of your Smite spells, you gain [Temporary Hit Points](../../core-rules/hit-points.md) equal to your [Charisma modifier](../../core-rules/abilities/charisma.md).

Can only have temporary hit points from one source.

## Technical details

UID

`MAG_Paladin_SmiteSpellsSupport_Helmet_Passive`

Stats functor context: `OnStatusApply`

## Condition: Temporary Hit Points (Bolstering Smite)

**[Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points_(Bolstering_Smite))**

- Gained Charisma modifier [temporary hit points](../../core-rules/hit-points.md) from Bolstering Smite.

## How to learn

Granted by the equipment:

- [Helmet of Smiting](../../equipment/headwear/helmet-of-smiting.md)

## Notes

- The spells that currently work with Bolstering Smite are: [Banishing Smite](../../spells/level-5/banishing-smite.md), [Blinding Smite](../../spells/level-3/blinding-smite.md), [Branding Smite](../../spells/level-2/branding-smite.md), [Searing Smite](../../spells/level-1/searing-smite.md), and [Wrathful Smite](../../spells/level-1/wrathful-smite.md).

## Bugs

- Bolstering Smite does not function with [Thunderous Smite](../../spells/level-1/thunderous-smite.md) or [Staggering Smite](../../spells/level-4/staggering-smite.md).
- Any application of [Frightened](../../conditions/frightened.md) by the wearer triggers Bolstering Smite.
- Though not stated in the description, the temporary hit points only last for two turns.
  - The temporary hit points only have a `StackPriority` of 1, and as such are overridden by any other source of temporary hit points which have a `StackPriority` of 1 or higher, even if the new source is of a lesser value.
