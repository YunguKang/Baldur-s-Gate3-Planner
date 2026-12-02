---
id: become-the-bulwark
title_en: Become the Bulwark
section: features/passive
source_url: https://bg3.wiki/wiki/Become_the_Bulwark
source_revision: 432113
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_OfDefense_Gloves_Passive
---

# Become the Bulwark

**Become the Bulwark** is a passive feature that enhances the user's defence if they are not wearing any armour.

## Description

You gain a +2 bonus to [Armour Class](../../core-rules/armour-class.md) as long as you are not wearing [armour](../../equipment/armour/armour.md) or holding a [shield](../../equipment/other/shields-equipment.md).

## Technical details

UID

`MAG_OfDefense_Gloves_Passive`

Property flags: Highlighted

Boost context: `OnCreate`, `OnEquip`

## How to learn

Granted by the equipment:

- [Bracers of Defence](../../equipment/handwear/bracers-of-defence.md)

## Bugs

- [Helldusk Armour](../../equipment/armour/helldusk-armour.md) and [Elven Chain](../../equipment/armour/elven-chain.md) lack an [armour proficiency](../../core-rules/proficiency.md) group, and so can be worn by any character without incurring the normal penalties for lacking proficiency. Because they lack a proficiency group, both armours are not seen as armour proper by Become the Bulwark and can therefore be used in combination with it.
