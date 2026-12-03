---
id: personal-space
title_en: Personal Space
section: features/passive
source_url: https://bg3.wiki/wiki/Personal_Space
source_revision: 432953
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Shove_ACboost
---

# Personal Space

**Personal Space** is a passive feature that improves the wearer's Armor Class after shoving.

## Description

After shoving an enemy*[See Notes]*, the wearer gains a +1 to their [Armour Class](../../core-rules/armour-class.md) until their next turn.

## Technical details

UID

`MAG_Shove_ACboost`

Stats functor context: `OnPush`

## Condition: Enhanced Armour Class

**[Enhanced Armour Class](../../conditions/enhanced-armour-class.md)**

Duration: 1 turn

- [Armour Class](../../core-rules/armour-class.md) increased by 1.

## How to learn

Granted by the equipment:

- [Bracing Band](../../equipment/rings/bracing-band.md)

## Notes

- The effect is capped at 1 stack; pushing more than one enemy during the same turn does not grant additional benefits.
- The effect triggers when pushing an enemy in any manner, not just with [Shove](../actions/shove.md). For example, hitting an enemy with [Repelling Blast](repelling-blast.md) also provides the +1 AC. This effect is also triggered by:
  - [Thorn Whip](../../spells/level-0/thorn-whip.md) (and the [Sorrowful Lash](../../spells/level-0/sorrowful-lash.md) variety)
  - [Mobile Flourish (Ranged)](../actions/mobile-flourish-ranged.md) and [Mobile Flourish (Melee)](../actions/mobile-flourish-melee.md)
  - [Flurry of Blows: Push](../actions/flurry-of-blows-push.md)
  - [Bull Rush](../actions/bull-rush.md)
  - [Arrow of Roaring Thunder](../../items/consumables/arrow-of-roaring-thunder.md)
  - And any other action that pushes or pulls
