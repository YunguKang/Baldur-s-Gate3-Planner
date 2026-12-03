---
id: pounce-alioramus
title_en: Pounce (Alioramus)
section: features/actions
source_url: https://bg3.wiki/wiki/Pounce_(Alioramus)
source_revision: 421961
source_lastmod: '2026-11-28T13:27:45Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Movement-expending actions
- Sources of Bludgeoning damage
uids:
- Projectile_Pounce_Alioramus
- Projectile_Jump_Knockdown_AOE_Alioramus
properties:
  Cost: Bonus Action + 3 m (10 ft) Movement Speed
  'Damage: 2~8 + modifiers': 1d4 + Dexterity modifier Bludgeoning (To primary target) + 1d4 + Dexterity modifier Bludgeoning (To all targets in the radius)
  Details:
  - STR Save (Spell save DC)
  - 'Range: 10 m (33 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Recharge: Per turn'
---

# Pounce (Alioramus)

> This article is about the Alioramus action. For other uses, see [Pounce (disambiguation)](https://bg3.wiki/wiki/Pounce_(disambiguation)).

**Pounce** is an action that allows [Alioramus](../../races/alioramus.md) to leap onto enemies.

## Description

Leap at a target to bite it and possibly knock nearby enemies [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + 3 m (10 ft) [Movement Speed](../../core-rules/resources.md)
- **Damage: 2~8 + modifiers**: 1d4 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) (To primary target)+ 1d4 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) (To all targets in the radius)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 10 m (33 ft)
  - AoE: 3 m (10 ft) Radius
  - Recharge: Per turn

## Technical details

UIDs

`Projectile_Pounce_Alioramus`

Actual action

`Projectile_Jump_Knockdown_AOE_Alioramus`

Explosion action triggered on landing

Spell flags

CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), NoAOEDamageOnLand, [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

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

Used by creatures: [Chult Alioramus](../../creatures/chult-alioramus.md) and [Chult Alioramus Colossa](../../creatures/chult-alioramus-colossa.md)
