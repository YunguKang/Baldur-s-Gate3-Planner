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

While the wearer has [Mage Armour](https://bg3.wiki/wiki/Mage_Armour_(condition)), each successful [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) causes the source of the Saving Throw to take 1d4 [Radiant](https://bg3.wiki/wiki/Radiant) damage.

## Technical details

UID

`MAG_Selunite_LunarProtection_Passive`

Stats functor context: `OnAttacked`

## How to learn

Granted by the equipment:

- [Moon Devotion Robe](https://bg3.wiki/wiki/Moon_Devotion_Robe)

Used by creatures:

- [Isobel](https://bg3.wiki/wiki/Isobel)

## Bugs

- Selûne's Protection is not activated by [Lunar Bulwark](https://bg3.wiki/wiki/Lunar_Bulwark), despite both being granted by the Moon Devotion Robe. The wearer must instead have the regular version of [Mage Armour](https://bg3.wiki/wiki/Mage_Armour) cast on them for the passive's Radiant damage to function.
- Selûne's Protection does not work for saving throws made against non-spell effects, such as weapon actions.
