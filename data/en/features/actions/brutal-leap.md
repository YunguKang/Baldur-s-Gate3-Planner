---
id: brutal-leap
title_en: Brutal Leap
section: features/actions
source_url: https://bg3.wiki/wiki/Brutal_Leap
source_revision: 433648
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Movement-expending actions
uids:
- Projectile_MAG_Barbarian_BrutalLeap
- Projectile_Jump_Minotaur
properties:
  Cost: Bonus Action + 3 m (10 ft) Movement Speed
  Details:
  - STR Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Recharge: Per turn'
---

# Brutal Leap

**Brutal Leap** is a class action available to [Minotaurs](https://bg3.wiki/wiki/Minotaur) that allows them to leap and damage foes.

## Description

Leap at a target and possibly knock it [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + 3 m (10 ft) [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 9 m (30 ft)
  - AoE: 3 m (10 ft) Radius
  - Recharge: Per turn

## Technical details

UIDs

`Projectile_MAG_Barbarian_BrutalLeap`

Version available to players through Bonespike Boots

`Projectile_Jump_Minotaur`

NPC-only version

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), [Invisible](https://bg3.wiki/wiki/Invisible_(spell_flag)), [IsJump](https://bg3.wiki/wiki/IsJump_(spell_flag)), [Stealth](https://bg3.wiki/wiki/Stealth_(spell_flag)), [Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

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

Granted by items:

- [Bonespike Boots](https://bg3.wiki/wiki/Bonespike_Boots)

Used by creatures: [Minotaur](https://bg3.wiki/wiki/Minotaur)

## Notes

- The prone effect is applied to every enemy in a 3 m (10 ft) radius.
- The base range is 9 m (30 ft) and does not scale with Strength like a normal [Jump](https://bg3.wiki/wiki/Jump). Other bonuses to jump range like [Enhance Leap](https://bg3.wiki/wiki/Enhance_Leap) and [Athlete](https://bg3.wiki/wiki/Athlete) *do* increase Brutal Leap's range. In particular, the [Refined Vaulting](https://bg3.wiki/wiki/Refined_Vaulting) passive also granted by the Bonespike Boots increases the range to 10.5 m (35 ft). The ingame tooltip does not use decimals so it will state 11 metres instead of the actual 10.5 that the wearer receives.
- Rage is persisted by using this ability, whether targets fail the save or not.
- Sanctuary is maintained while using this ability, whether targets fail the save or not.
