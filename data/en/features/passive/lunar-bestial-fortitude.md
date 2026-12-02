---
id: lunar-bestial-fortitude
title_en: Lunar Bestial Fortitude
section: features/passive
source_url: https://bg3.wiki/wiki/Lunar_Bestial_Fortitude
source_revision: 432800
source_lastmod: '2026-11-28T13:23:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Druid_Wildshape_SpellResistance_Passive
---

# Lunar Bestial Fortitude

**Lunar Bestial Fortitude** is a passive feature granted by [Armour of Moonbasking](https://bg3.wiki/wiki/Armour_of_Moonbasking).

## Description

You have a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class). You also have [Advantage](https://bg3.wiki/wiki/Advantage) on [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) against spells. This effect persists while using your druidic [Wild Shape](https://bg3.wiki/wiki/Wild_Shape) ability.

## Technical details

UID

`MAG_Druid_Wildshape_SpellResistance_Passive`

Stats functor context: `OnStatusApplied`

## Condition: Lunar Protection

**[Lunar Protection](https://bg3.wiki/wiki/Lunar_Protection)**

- You have a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Advantage](https://bg3.wiki/wiki/Advantage) on [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) against spells - even when Wild-Shaped.

## How to learn

Granted by the equipment:

- [Armour of Moonbasking](https://bg3.wiki/wiki/Armour_of_Moonbasking)

## Notes

- Circle of the Stars [Starry Form](https://bg3.wiki/wiki/Starry_Form) counts as [Wild Shape](https://bg3.wiki/wiki/Wild_Shape) for the purposes of **Lunar Bestial Fortitude**.

## Bugs

- [Lunar Protection](https://bg3.wiki/wiki/Lunar_Protection) granted by **Lunar Bestial Fortitude** incorrectly states it provides a +1d4 bonus to Armour Class; it is a flat +2 bonus.
- Lunar Protection persists on the character after unequipping Armour of Moonbasking while affected by Starry Form.
- When affected by a Starry Form, the bonus AC is applied a second time, resulting in a total AC bonus of 4.
