---
id: evasive-instinct
title_en: Evasive Instinct
section: features/passive
source_url: https://bg3.wiki/wiki/Evasive_Instinct
source_revision: 432520
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Barbarian_Boots_BoneSpike_Defense_Passive
---

# Evasive Instinct

**Evasive Instinct** is a passive feature that increases your defenses so long as you're not wearing armor.

## Description

You have a +1 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) as long as you are not wearing [armour](https://bg3.wiki/wiki/Armour) or holding a [shield](https://bg3.wiki/wiki/Shields).

## Technical details

UID

`MAG_Barbarian_Boots_BoneSpike_Defense_Passive`

Property flags: Highlighted

Boost context: `OnCreate`, `OnEquip`

## How to learn

Granted by the equipment:

- [Bonespike Boots](https://bg3.wiki/wiki/Bonespike_Boots)

## Bugs

- [Helldusk Armour](https://bg3.wiki/wiki/Helldusk_Armour) and [Elven Chain](https://bg3.wiki/wiki/Elven_Chain) lack an [armour proficiency](https://bg3.wiki/wiki/Armour_proficiency) group, and so can be worn by any character without incurring the normal penalties for lacking proficiency. Because they lack a proficiency group, both armours are not seen as armour proper by Evasive Instinct and can therefore be used in combination with it.
