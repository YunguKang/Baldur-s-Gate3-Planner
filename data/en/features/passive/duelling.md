---
id: duelling
title_en: Duelling
section: features/passive
source_url: https://bg3.wiki/wiki/Duelling
source_revision: 432309
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Fighting styles
uids:
- FightingStyle_Dueling
---

# Duelling

**Duelling** is a [fighting style](../other/fighting-style.md) passive feature.

## Description

When you are wielding a melee weapon that is not Two-Handed in one hand, and no weapon in the other, you deal an additional 2 damage with that weapon.

You can carry a shield in your free hand and still gain this bonus.

## Technical details

UID

`FightingStyle_Dueling`

Property flags: Highlighted

## How to learn

Classes:

- Class level 1: [Fighter](../../classes/fighter.md)
- Class level 2: [Ranger](../../classes/ranger.md) and [Paladin](../../classes/paladin.md)
- Class level 3: [College of Swords](../../classes/subclasses/college-of-swords.md)
- Class level 10: [Champion](../../classes/subclasses/champion.md)

Used by creatures:

- [Bareki](https://bg3.wiki/wiki/Bareki), [Esther](../../creatures/esther.md), [Pollo the Muscle](https://bg3.wiki/wiki/Pollo_the_Muscle), [Robust Guardian](https://bg3.wiki/wiki/Robust_Guardian)

## Notes

- This passive adds its damage to [Throw](../actions/throw.md) attacks with [Thrown](../../equipment/weapon-properties/thrown.md) weapons that hit while wielding a qualifying weapon with the melee weapon set selected. The Thrown weapon cannot be equipped prior to Throwing it, unless it is dual wielded and in the main hand.
  - If the Thrown weapon is in the off-hand, it does not receive the bonus damage unless no ranged weapon is equipped.
  - The bonus damage is added even if the Thrown weapon is [Two-Handed](../../equipment/weapon-properties/two-handed.md).
  - This feature is tedious to use when Throwing [homing weapons](../../equipment/sets/homing-weapons.md), as the weapon always returns to the off-hand when being dual wielded. Gaining the bonus damage of Duelling requires a character to unequip the homing weapon after each Throw and then switch back to their melee weapon set before Throwing it again.
- Prior to Patch 8, the description implied that Versatile weapons could not be used to gain the bonus damage.

## Bugs

- A thrown Duelling weapon does not receive any additional damage unless it possesses the [Thrown](../../equipment/weapon-properties/thrown.md) weapon property.
