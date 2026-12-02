---
id: breezeswift-speed
title_en: Breezeswift Speed
section: features/passive
source_url: https://bg3.wiki/wiki/Breezeswift_Speed
source_revision: 432142
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Monk_Armor_WindStance_Passive
---

# Breezeswift Speed

**Breezeswift Speed** is a passive feature that increases a monk's attacks.

## Description

While using [Step of the Wind](../../conditions/step-of-the-wind.md), your next [Attack Roll](../../core-rules/attacks.md) has [Advantage](../../core-rules/advantage.md) and deals an additional 1d8 [Force](../../core-rules/damage-types/force.md) damage.

## Technical details

UID

`MAG_Monk_Armor_WindStance_Passive`

Stats functor context: `OnCast`

## Condition: Swift as Wind

**[Swift as Wind](https://bg3.wiki/wiki/Swift_as_Wind)**

Duration: 1 turn

- Your next weapon attack has [Advantage](../../core-rules/advantage.md). That attack deals an additional 1d8 [Force](../../core-rules/damage-types/force.md).

## How to learn

Granted by the equipment:

- [Garb of the Land and Sky](../../equipment/armour/garb-of-the-land-and-sky.md)

## Notes

- The effect of Breezeswift Speed is dispelled when landing a successful weapon attack, but can boost attacks other than with proper weapons.
  - The [Advantage](../../core-rules/advantage.md) component of the effect applies to *all* attack rolls including unarmed attacks, throwing items, and spells. When making one of these (non-weapon) attacks, the effect remains.
  - The damage component applies to [thrown](https://bg3.wiki/wiki/Throwing) weapons as well. Again, the effect is not lost when making a throwing attack, so Breezeswift Speed can be used buff the damage of all throwing attacks in a turn.

## Bugs

- **Breezeswift Speed** provides [Swift as Wind](https://bg3.wiki/wiki/Swift_as_Wind), which is only removed when making a weapon attack, as opposed to the next attack roll.
  - Breezeswift Speed states it affects the next "Attack Roll", while Swift As Wind states it affects the next "weapon attack".
- While active, Swift As Wind affects all attack rolls but only increases weapon damage.
