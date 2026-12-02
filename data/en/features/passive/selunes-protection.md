---
id: selunes-protection
title_en: Selûne's Protection
section: features/passive
source_url: https://bg3.wiki/wiki/Selûne's_Protection
source_revision: 443017
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Selunite_LunarProtection_Passive
---

# Selûne's Protection

**Selûne's Protection** is a passive feature that increases your defenses against spells.

## Description

While the wearer has [Mage Armour](../../conditions/mage-armour-condition.md), each successful [Saving Throw](../../core-rules/saving-throws.md) causes the source of the Saving Throw to take 1d4 [Radiant](../../core-rules/damage-types/radiant.md) damage.

## Technical details

UID

`MAG_Selunite_LunarProtection_Passive`

Stats functor context: `OnAttacked`

## How to learn

Granted by the equipment:

- [Moon Devotion Robe](../../equipment/armour/moon-devotion-robe.md)

Used by creatures:

- [Isobel](../../creatures/isobel.md)

## Bugs

- Selûne's Protection is not activated by [Lunar Bulwark](../../spells/level-1/lunar-bulwark.md), despite both being granted by the Moon Devotion Robe. The wearer must instead have the regular version of [Mage Armour](../../spells/level-1/mage-armour.md) cast on them for the passive's Radiant damage to function.
- Selûne's Protection does not work for saving throws made against non-spell effects, such as weapon actions.
