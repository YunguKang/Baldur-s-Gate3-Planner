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

> See also: [Infernal Retribution](infernal-retribution.md)

**Lesser Infernal Retribution** is a passive feature that retaliates against enemies with a bit of fire.

## Description

When you are hit by a foe within 2 m (7 ft), it might take 1d4 [Fire](../../core-rules/damage-types/fire.md) damage.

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

- [Flawed Helldusk Armour](../../equipment/armour/flawed-helldusk-armour.md)

## Notes

- **Lesser Infernal Retribution** requires a [DC](../../core-rules/dice-rolls.md) 13 [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) in order to deal damage.
- This does not trigger [Heat](../../conditions/heat.md) while wearing [Thermoarcanic Gloves](../../equipment/handwear/thermoarcanic-gloves.md) or having [Gripped by Kereska's Flame](../../conditions/gripped-by-kereskas-flame.md).

## Bugs

- The required saving throw for **Lesser Infernal Retribution** is attributed in the combat log to the wearer of the armour, rather than the attacker, but is correctly rolled by the attacker.
- Though Lesser Infernal Retribution states an attacker must be within 2 m (7 ft), it actually only triggers on a melee attack.
