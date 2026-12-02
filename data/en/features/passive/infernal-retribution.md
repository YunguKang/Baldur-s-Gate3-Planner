---
id: infernal-retribution
title_en: Infernal Retribution
section: features/passive
source_url: https://bg3.wiki/wiki/Infernal_Retribution
source_revision: 437849
source_lastmod: '2026-11-28T13:22:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Infernal_Plate_Armor_Passive
---

# Infernal Retribution

> See also: [Lesser Infernal Retribution](lesser-infernal-retribution.md)

**Infernal Retribution** is a passive feature that burns an attacker whenever the wearer succeeds a Saving Throw.

## Description

When you succeed a [Saving Throw](../../core-rules/saving-throws.md), the caster receives [Burning](../../conditions/burning-orthonic.md) for 3 turns.

## Technical details

UID

`MAG_Infernal_Plate_Armor_Passive`

Stats functor context: `OnAttacked`

## Condition: Burning (Orthonic)

**[Burning](../../conditions/burning-orthonic.md)**

Duration: 3 turns

- Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Granted by the equipment:

- [Helldusk Armour](../../equipment/armour/helldusk-armour.md)

Used by creatures:

- [Raphael](https://bg3.wiki/wiki/Raphael)

## Notes

- Infernal Retribution states it applies [Burning](../../conditions/burning.md), but it actually applies [Burning (Orthonic)](../../conditions/burning-orthonic.md).

## Brief preview

On a successful [save](../../core-rules/saving-throws.md), inflicts [Burning](../../conditions/burning-orthonic.md) on the caster that forced the save.
