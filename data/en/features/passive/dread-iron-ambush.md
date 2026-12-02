---
id: dread-iron-ambush
title_en: Dread Iron Ambush
section: features/passive
source_url: https://bg3.wiki/wiki/Dread_Iron_Ambush
source_revision: 432296
source_lastmod: '2026-11-28T13:23:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Zhentarim_SleeperDagger_Passive
---

# Dread Iron Ambush

**Dread Iron Ambush** is a passive feature that increases the damage of your weapon while you are hidden.

## Description

While its wielder is hidden, this weapon deals an extra 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md).

## Technical details

UID

`MAG_Zhentarim_SleeperDagger_Passive`

Stats functor context: `OnStatusApplied`

## Condition: Lethal Concealment

**[Lethal Concealment](https://bg3.wiki/wiki/Lethal_Concealment)**

- Deal an additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) while [Hidden](../../conditions/hiding.md).

## How to learn

Granted by the weapons:

- [Dread Iron Dagger](../../equipment/weapons/dread-iron-dagger.md)

## Bugs

- Dread Iron Ambush affects all weapon attacks while equipped, not just the weapon with the passive feature.
- The Lethal Concealment condition granted by Dread Iron Ambush remains even when the dagger is unequipped.
