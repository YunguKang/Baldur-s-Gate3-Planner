---
id: fury-in-the-marrow
title_en: Fury In The Marrow
section: features/passive
source_url: https://bg3.wiki/wiki/Fury_In_The_Marrow
source_revision: 432585
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Barbarian_Helmet_BoneSpike_Passive
---

# Fury In The Marrow

**Fury In The Marrow** is a passive feature that damages enemies when you rage.

## Description

When you [Rage](../actions/rage.md), hostile creatures in a 3 m (10 ft) radius must succeed a [Weapon Action DC](../../core-rules/dice-rolls.md) [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md) or take 2d4 [Psychic](../../core-rules/damage-types/psychic.md) damage. The targets receive half damage on a save.*[See: Bugs]*

## Technical details

UID

`MAG_Barbarian_Helmet_BoneSpike_Passive`

Stats functor context: `OnStatusApply`

## How to learn

Granted by the equipment:

- [Bonespike Helmet](../../equipment/headwear/bonespike-helmet.md)

## Notes

- The 2-8 Psychic damage mentioned in the in-game tooltip of Fury in the Marrow is, specifically, 2d4 Psychic damage.

## Bugs

- Hostile creatures that succeed on a Wisdom saving throw against Fury In The Marrow receive no damage instead of half damage.
