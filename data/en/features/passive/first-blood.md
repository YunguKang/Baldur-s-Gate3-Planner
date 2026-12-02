---
id: first-blood
title_en: First Blood
section: features/passive
source_url: https://bg3.wiki/wiki/First_Blood
source_revision: 432563
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- LOW_BhaalAmulet_Passive
---

# First Blood

> For the achievement, see [First Blood](../../meta/achievements.md).

**First Blood** is a passive feature that causes targets to bleed.

## Description

On a hit, inflict [Bleeding](../../conditions/bleeding.md) upon targets that have maximum [Hit Points](../../core-rules/hit-points.md).

## Technical details

UID

`LOW_BhaalAmulet_Passive`

Stats functor context: `OnAttack`

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Granted by the equipment:

- [Amulet of Bhaal](../../equipment/amulets/amulet-of-bhaal.md)

Used by creatures:

- [Sarevok Anchev](../../creatures/sarevok-anchev.md)

## Bugs

- First Blood is non-functional in [Honour mode](../../core-rules/difficulty.md).

## Brief preview

Inflicts [Bleeding](../../conditions/bleeding.md) on targets with full [HP](https://bg3.wiki/wiki/HP).
