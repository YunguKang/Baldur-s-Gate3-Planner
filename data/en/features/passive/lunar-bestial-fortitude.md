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

**Lunar Bestial Fortitude** is a passive feature granted by [Armour of Moonbasking](../../equipment/armour/armour-of-moonbasking.md).

## Description

You have a +2 bonus to [Armour Class](../../core-rules/armour-class.md). You also have [Advantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against spells. This effect persists while using your druidic [Wild Shape](../actions/wild-shape.md) ability.

## Technical details

UID

`MAG_Druid_Wildshape_SpellResistance_Passive`

Stats functor context: `OnStatusApplied`

## Condition: Lunar Protection

**[Lunar Protection](https://bg3.wiki/wiki/Lunar_Protection)**

- You have a +2 bonus to [Armour Class](../../core-rules/armour-class.md) and [Advantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against spells - even when Wild-Shaped.

## How to learn

Granted by the equipment:

- [Armour of Moonbasking](../../equipment/armour/armour-of-moonbasking.md)

## Notes

- Circle of the Stars [Starry Form](starry-form.md) counts as [Wild Shape](../actions/wild-shape.md) for the purposes of **Lunar Bestial Fortitude**.

## Bugs

- [Lunar Protection](https://bg3.wiki/wiki/Lunar_Protection) granted by **Lunar Bestial Fortitude** incorrectly states it provides a +1d4 bonus to Armour Class; it is a flat +2 bonus.
- Lunar Protection persists on the character after unequipping Armour of Moonbasking while affected by Starry Form.
- When affected by a Starry Form, the bonus AC is applied a second time, resulting in a total AC bonus of 4.
