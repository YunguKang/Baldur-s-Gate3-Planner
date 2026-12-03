---
id: magic-club
title_en: Magic Club
section: features/passive
source_url: https://bg3.wiki/wiki/Magic_Club
source_revision: 432808
source_lastmod: '2026-11-28T13:22:17Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Bugs
- Passive features
uids:
- WoodWoad_MagicClub
---

# Magic Club

**Magic Club** is a passive feature applied to [Twisting Branch](../../equipment/weapons/twisting-branch.md) clubs carried by [Wood Woads](../../creatures/wood-woad.md). It causes the clubs to become magical weapons and deal extra damage.

## Description

In the [Wood Woad's](../../creatures/wood-woad.md) hand, a common [club](../../equipment/weapons/club.md) becomes magical and deals 3d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)[DRS](../../core-rules/damage-mechanics.md) damage extra.

## Technical details

UID

`WoodWoad_MagicClub`

Stats functor context: `OnDamage`

## How to learn

Used by creatures:

- [Wood Woad](../../creatures/wood-woad.md)

## Notes

- This effect is not applied to the [Twisting Branch](../../equipment/weapons/twisting-branch.md) that can be acquired as normal loot.

## Bugs

- Due to a coding error, the 3d4 extra damage from this feature is not magical despite the description saying it is.
- The 3d4 extra damage applies to *all* melee attacks instead of just weapon attacks, and it triggers twice if dual wielded. Most [damage riders](https://bg3.wiki/wiki/Damage_riders) also stack with each instance of this damage.
