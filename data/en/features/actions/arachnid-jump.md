---
id: arachnid-jump
title_en: Arachnid Jump
section: features/actions
source_url: https://bg3.wiki/wiki/Arachnid_Jump
source_revision: 414412
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
uids:
- Projectile_Jump_Spider
- Projectile_Jump_Spider_WildShape
- Projectile_Jump_Spider_Summon
- Projectile_Jump_Spider_Tiny
- Projectile_DEN_Jump_Spider
properties:
  Cost: Bonus Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Arachnid Jump

**Arachnid Jump** is a jump ability used by various spiders. Spiders use this ability to travel across terrain, potentially avoiding [Surface](../../core-rules/surfaces/surfaces.md) effects or traversing over a chasm. The total distance you can travel is affected by the Spider's [Strength](../../core-rules/abilities/strength.md).

## Description

Jump up, down, and across. Your [Strength](../../core-rules/abilities/strength.md) affects how far you can jump.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UIDs

`Projectile_Jump_Spider`

Generic version used by several spiders

`Projectile_Jump_Spider_WildShape`

Used by the Spider wild shape

`Projectile_Jump_Spider_Summon`

Used by the Wolf Spider Ranger's Companion

`Projectile_Jump_Spider_Tiny`

Used by small spiders

`Projectile_DEN_Jump_Spider`

Used by the sword spiders in the goblin camp

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Used by creatures: [Conjured Spider (Find Familiar)](../../creatures/conjured-spider-find-familiar.md), [Conjured Spider (Shooting Spider Companion)](../../creatures/conjured-spider-shooting-spider-companion.md), [Phase Spider](https://bg3.wiki/wiki/Phase_Spider), [Phase Spider Matriarch](../../creatures/phase-spider-matriarch.md), [Spider](../../races/spider.md), and [Wild Shape: Spider](wild-shape-spider.md)

## Notes

- The base range of the jump is 9 m (30 ft) and scales with [Strength](../../core-rules/abilities/strength.md) and other modifiers the same as a normal [Jump](jump.md). With the spider's 14 Strength and no other modifiers, the range is 11 m (37 ft).
