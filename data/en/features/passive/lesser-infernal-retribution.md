---
id: lesser-infernal-retribution
title_en: Lesser Infernal Retribution
section: features/passive
source_url: https://bg3.wiki/wiki/Lesser_Infernal_Retribution
source_revision: 432778
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Lesser_Infernal_Plate_Armor_FireDamage_Passive
properties:
  _: 'Recharge: Per attack'
---

# Lesser Infernal Retribution

> See also: [Infernal Retribution](https://bg3.wiki/wiki/Infernal_Retribution)

**Lesser Infernal Retribution** is a passive feature that retaliates against enemies with a bit of fire.

## Description

When you are hit by a foe within 2 m (7 ft), it might take 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage.

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Lesser_Infernal_Plate_Armor_FireDamage_Passive`

Property flags: OncePerAttack

Stats functor context: `OnAttacked`

## How to learn

Granted by the equipment:

- [Flawed Helldusk Armour](https://bg3.wiki/wiki/Flawed_Helldusk_Armour)

## Notes

- **Lesser Infernal Retribution** requires a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 13 [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) in order to deal damage.
- This does not trigger [Heat](https://bg3.wiki/wiki/Heat) while wearing [Thermoarcanic Gloves](https://bg3.wiki/wiki/Thermoarcanic_Gloves) or having [Gripped by Kereska's Flame](https://bg3.wiki/wiki/Gripped_by_Kereska%27s_Flame).

## Bugs

- The required saving throw for **Lesser Infernal Retribution** is attributed in the combat log to the wearer of the armour, rather than the attacker, but is correctly rolled by the attacker.
- Though Lesser Infernal Retribution states an attacker must be within 2 m (7 ft), it actually only triggers on a melee attack.
