---
id: crushing-flight
title_en: Crushing Flight
section: features/actions
source_url: https://bg3.wiki/wiki/Crushing_Flight
source_revision: 417418
source_lastmod: '2026-11-28T13:28:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Movement-expending actions
uids:
- Projectile_Jump_Owlbear
properties:
  Cost: Bonus Action + 6 m (20 ft) Movement Speed
  Details:
  - STR Save (Spell save DC)
  - 'Range: 21 m (70 ft)'
  - 'Recharge: Per turn'
---

# Crushing Flight

> This article is about the version of the ability used by NPC owlbears. For the version available in Wild Shape: Owlbear form, see [Crushing Flight (Owlbear Wild Shape)](https://bg3.wiki/wiki/Crushing_Flight_(Owlbear_Wild_Shape)).

**Crushing Flight** is a class action used by [Owlbear](https://bg3.wiki/wiki/Owlbear) creatures which lets them leap at targets and potentially knock them prone.

## Description

Leap at a target, possibly knocking it [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + 6 m (20 ft) [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 21 m (70 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_Jump_Owlbear`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), [IsJump](https://bg3.wiki/wiki/IsJump_(spell_flag)), NoAOEDamageOnLand, [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Owlbear](https://bg3.wiki/wiki/Owlbear) and [Shadow Plush](https://bg3.wiki/wiki/Shadow_Plush)

## Notes

- The spellcasting ability used for the DC of this ability is [Intelligence](https://bg3.wiki/wiki/Intelligence). With the owlbear's Intelligence of 3, this provides a modifier of -4 to the DC.
- The owlbear does not take [fall damage](https://bg3.wiki/wiki/Fall_damage) upon landing.
