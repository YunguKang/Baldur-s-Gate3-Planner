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

While wearing the amulet, the wearer's jump and flying speed increase by 1.5 m (5 ft), and they gain the [Feather Fall](https://bg3.wiki/wiki/Feather_Fall_(condition)) condition. Feather Fall's effect will persist while the wearer is [Polymorphed](https://bg3.wiki/wiki/Polymorphed) or [Wild-Shaped](https://bg3.wiki/wiki/Wild_Shape).

## Technical details

UID

`MAG_RavenCharm_Passive`

Stats functor context: `OnStatusApplied`

## Condition: Feather Fall

**[Feather Fall](https://bg3.wiki/wiki/Feather_Fall_(condition))**

Duration: Permanent

- Rate of falling is slowed, granting [Immunity](https://bg3.wiki/wiki/Damage_Types#Immunity) to [Falling damage](https://bg3.wiki/wiki/Falling_damage).

## How to learn

Granted by the equipment:

- [Corvid Token](https://bg3.wiki/wiki/Corvid_Token)

## Notes

- Although many conditions from worn equipment are lost upon shapeshifting, Boon of the Raven Queen still triggers its condition when any condition in the [Polymorph Beast Shape](https://bg3.wiki/wiki/Polymorph_Beast_Shape_(status_group)) status group is applied.

## Bugs

- The jumping distance increase applies *twice* when affected by any of the [Starry Form](https://bg3.wiki/wiki/Starry_Form) Wild Shapes, providing an increase of 3 m (10 ft).
