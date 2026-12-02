---
id: prey-decelerator
title_en: Prey Decelerator
section: features/passive
source_url: https://bg3.wiki/wiki/Prey_Decelerator
source_revision: 432963
source_lastmod: '2026-11-28T13:24:00Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_BG_SlowedOnCrit_Passive
---

# Prey Decelerator

**Prey Decelerator** is a passive feature that slows down targets you critically hit.

## Description

When this weapon lands a [Critical Hit](../../core-rules/critical-hit.md), it also [Slows](../../conditions/slowed.md) the target creature.

## Technical details

UID

`MAG_BG_SlowedOnCrit_Passive`

Stats functor context: `OnDamage`

## Condition: Slowed

**[Slowed](../../conditions/slowed.md)**

Duration: 2 turns

- Affected entity's [Movement Speed](../../core-rules/resources.md) is halved, and its [Armour Class](../../core-rules/armour-class.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) are reduced by 2.
- The entity can't take [Reactions](../../core-rules/resources.md)*[[See Notes](../../conditions/slowed.md)]* or make more than 1 attack per turn,*[[See: Bugs](../../conditions/slowed.md)]* and can only take either an [Action](../../core-rules/resources.md) or a [Bonus Action](../../core-rules/resources.md).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](../../conditions/slowed.md)]*

## How to learn

Granted by the weapons:

- [Blightbringer](../../equipment/weapons/blightbringer.md)

## Notes

- The Slow condition is only applied on attacks made with the weapon that has the Prey Decelerator feature.
