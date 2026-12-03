---
id: craterous-wounds
title_en: Craterous Wounds
section: features/passive
source_url: https://bg3.wiki/wiki/Craterous_Wounds
source_revision: 432197
source_lastmod: '2026-11-28T13:25:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Critical_Force_Critical_Passive
---

# Craterous Wounds

**Craterous Wounds** is a passive feature that adds additional force damage on a critical hit.

## Description

Whenever you score a [Critical Hit](../../core-rules/critical-hit.md), deal an additional 1d6 [Force](../../core-rules/damage-types/force.md)[DRS](../../core-rules/damage-mechanics.md) damage.

## Technical details

UID

`MAG_Critical_Force_Critical_Passive`

Stats functor context: `OnDamage`

## How to learn

Granted by the equipment:

- [Craterflesh Gloves](../../equipment/handwear/craterflesh-gloves.md)

## Notes

- Craterous Wounds is one of few [DRS](../../core-rules/damage-mechanics.md) that still works in Honour mode.

## Bugs

- Craterous Wounds actually deals an additional 2d6 [Force](../../core-rules/damage-types/force.md) damage, as the damage is doubled due to being a [critical hit](../../core-rules/critical-hit.md).
  - When damage is added to a spell or unarmed attack, it is not listed as Craterous Wounds in the combat log.
- [Throw](../actions/throw.md) with a weapon with the [Thrown](../../equipment/weapon-properties/thrown.md) property activates Craterous Wounds an additional time.
  - [Elemental Cleaver](../actions/elemental-cleaver.md) or [Throwing: Lightning Damage](throwing-lightning-damage.md) activates Craterous Wounds an additional time. When combined, it results in Craterous Wounds activating three times on a critical hit Throw attack.
