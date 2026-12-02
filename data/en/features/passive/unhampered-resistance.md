---
id: unhampered-resistance
title_en: Unhampered Resistance
section: features/passive
source_url: https://bg3.wiki/wiki/Unhampered_Resistance
source_revision: 433396
source_lastmod: '2026-11-28T13:23:25Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- UNI_RepeatStaff_Passive
---

# Unhampered Resistance

**Unhampered Resistance** is a passive feature that increases the user's [saving throws](../../core-rules/saving-throws.md) while not wearing [armour](../../equipment/armour/armour.md).

## Description

While the wielder is not wearing armour, they receive a +2 bonus to [Saving Throws](../../core-rules/saving-throws.md).

## Technical details

UID

`UNI_RepeatStaff_Passive`

Boost context: `OnCreate`, `OnEquip`

## How to learn

Granted by the weapons:

- [Corellon's Grace](../../equipment/weapons/corellons-grace.md)

## Notes

- Unhampered Resistance works even if the wielder is holding a [shield](../../equipment/other/shields-equipment.md).

## Bugs

- [Helldusk Armour](../../equipment/armour/helldusk-armour.md) and [Elven Chain](../../equipment/armour/elven-chain.md) lack an [armour proficiency](../../core-rules/proficiency.md) group, and so can be worn by any character without incurring the normal penalties for lacking proficiency. Because they lack a proficiency group, both armours are not seen as armour proper by Unhampered Resistance and can therefore be used in combination with it.
