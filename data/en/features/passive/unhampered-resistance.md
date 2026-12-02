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

**Unhampered Resistance** is a passive feature that increases the user's [saving throws](https://bg3.wiki/wiki/Saving_throws) while not wearing [armour](https://bg3.wiki/wiki/Armour).

## Description

While the wielder is not wearing armour, they receive a +2 bonus to [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## Technical details

UID

`UNI_RepeatStaff_Passive`

Boost context: `OnCreate`, `OnEquip`

## How to learn

Granted by the weapons:

- [Corellon's Grace](https://bg3.wiki/wiki/Corellon%27s_Grace)

## Notes

- Unhampered Resistance works even if the wielder is holding a [shield](https://bg3.wiki/wiki/Shields_(equipment)).

## Bugs

- [Helldusk Armour](https://bg3.wiki/wiki/Helldusk_Armour) and [Elven Chain](https://bg3.wiki/wiki/Elven_Chain) lack an [armour proficiency](https://bg3.wiki/wiki/Armour_proficiency) group, and so can be worn by any character without incurring the normal penalties for lacking proficiency. Because they lack a proficiency group, both armours are not seen as armour proper by Unhampered Resistance and can therefore be used in combination with it.
