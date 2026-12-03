---
id: chilling-overflow
title_en: Chilling Overflow
section: features/actions
source_url: https://bg3.wiki/wiki/Chilling_Overflow
source_revision: 427031
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Class actions
- Sources of Cold damage
uids:
- Shout_MixChangeExplosion_Cold_Brewer
properties:
  Details:
  - 'Range: Self'
  - 'AoE: 5 m (17 ft) Radius'
---

# Chilling Overflow

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Chilling Overflow** is a legendary action available to [Thisobald Thorm](../../creatures/thisobald-thorm.md) in Honour mode when his brew type is [Cold](../../core-rules/damage-types/cold.md).

## Description

Thisobald's unstable brew overflows, dealing 6d6 [Cold](../../core-rules/damage-types/cold.md) to surrounding enemies and empowering his allies with a [Cold Brew](../../conditions/cold-brew.md).

## Properties

Damage: 6~366d6 [Cold](../../core-rules/damage-types/cold.md)

- **Details**
  - Range: Self
  - AoE: 5 m (17 ft) Radius

## Technical details

UID

`Shout_MixChangeExplosion_Cold_Brewer`

## Condition: Cold Brew

**[Cold Brew](../../conditions/cold-brew.md)**

Duration: 1 turn

- Affected entity deals an additional 2d6 [Cold](../../core-rules/damage-types/cold.md) damage while infused with Thisobald's current brew.

## Condition: Slowed

**[Slowed](../../conditions/slowed.md)**

Duration: 2 turns

- Affected entity's [Movement Speed](../../core-rules/resources.md) is halved, and its [Armour Class](../../core-rules/armour-class.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) are reduced by 2.
- The entity can't take [Reactions](../../core-rules/resources.md)*[[See Notes](../../conditions/slowed.md)]* or make more than 1 attack per turn,*[[See: Bugs](../../conditions/slowed.md)]* and can only take either an [Action](../../core-rules/resources.md) or a [Bonus Action](../../core-rules/resources.md).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](../../conditions/slowed.md)]*

## How to learn

Used by creatures: [Thisobald Thorm](../../creatures/thisobald-thorm.md)

## Notes

- In [Patch #7](../../meta/patch-notes.md) the damage was increased from 3d6 and the Slowed condition was added.
