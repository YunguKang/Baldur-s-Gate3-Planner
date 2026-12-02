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

**Pounce** is an action that allows [Alioramus](https://bg3.wiki/wiki/Alioramus) to leap onto enemies.

## Description

Leap at a target to bite it and possibly knock nearby enemies [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + 3 m (10 ft) [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed)
- **Damage: 2~8 + modifiers**: 1d4 + [Dexterity modifier](https://bg3.wiki/wiki/Dexterity#Dexterity_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) (To primary target)+ 1d4 + [Dexterity modifier](https://bg3.wiki/wiki/Dexterity#Dexterity_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) (To all targets in the radius)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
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

CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), [IsJump](https://bg3.wiki/wiki/IsJump_(spell_flag)), NoAOEDamageOnLand, [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Chult Alioramus](https://bg3.wiki/wiki/Chult_Alioramus) and [Chult Alioramus Colossa](https://bg3.wiki/wiki/Chult_Alioramus_Colossa)
