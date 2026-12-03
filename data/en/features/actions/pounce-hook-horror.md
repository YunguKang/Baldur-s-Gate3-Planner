---
id: pounce-hook-horror
title_en: Pounce (Hook Horror)
section: features/actions
source_url: https://bg3.wiki/wiki/Pounce_(Hook_Horror)
source_revision: 421963
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Movement-expending actions
uids:
- Projectile_Jump_HookHorror
properties:
  Cost: Bonus Action + 3 m (10 ft) Movement Speed
  Details:
  - STR Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Pounce (Hook Horror)

> This article is about the Hook Horror action. For other uses, see [Pounce (disambiguation)](https://bg3.wiki/wiki/Pounce_(disambiguation)).

**Pounce** is a class action used by [Hook Horrors](https://bg3.wiki/wiki/Hook_Horror). Hook Horrors use this ability to leap onto enemies and knock them over.

## Description

Leap at a target, possibly knocking it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + 3 m (10 ft) [Movement Speed](../../core-rules/resources.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_Jump_HookHorror`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Hook Horror](https://bg3.wiki/wiki/Hook_Horror)
