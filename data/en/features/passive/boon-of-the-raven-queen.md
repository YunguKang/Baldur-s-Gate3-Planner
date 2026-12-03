---
id: boon-of-the-raven-queen
title_en: Boon of the Raven Queen
section: features/passive
source_url: https://bg3.wiki/wiki/Boon_of_the_Raven_Queen
source_revision: 432132
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_RavenCharm_Passive
---

# Boon of the Raven Queen

**Boon of the Raven Queen** is a passive feature. It boosts the wearer's shapeshifting ability and grants the ability to float down gracefully from a tall height.

## Description

While wearing the amulet, the wearer's jump and flying speed increase by 1.5 m (5 ft), and they gain the [Feather Fall](../../conditions/feather-fall-condition.md) condition. Feather Fall's effect will persist while the wearer is [Polymorphed](../../conditions/polymorphed.md) or [Wild-Shaped](../actions/wild-shape.md).

## Technical details

UID

`MAG_RavenCharm_Passive`

Stats functor context: `OnStatusApplied`

## Condition: Feather Fall

**[Feather Fall](../../conditions/feather-fall-condition.md)**

Duration: Permanent

- Rate of falling is slowed, granting [Immunity](../../core-rules/damage.md) to [Falling damage](../../core-rules/falling-damage.md).

## How to learn

Granted by the equipment:

- [Corvid Token](../../equipment/amulets/corvid-token.md)

## Notes

- Although many conditions from worn equipment are lost upon shapeshifting, Boon of the Raven Queen still triggers its condition when any condition in the [Polymorph Beast Shape](../../conditions/technical/polymorph-beast-shape-status-group.md) status group is applied.

## Bugs

- The jumping distance increase applies *twice* when affected by any of the [Starry Form](starry-form.md) Wild Shapes, providing an increase of 3 m (10 ft).
