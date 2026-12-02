---
id: multiattack-flesh
title_en: Multiattack (Flesh)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Flesh)
source_revision: 449132
source_lastmod: '2026-11-28T13:25:29Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_Multiattack_FleshGolem
- Target_Multiattack_FleshGolem_EasyMode
properties:
  Cost: Action
  'Damage: 8~64 + modifiers': 4d8 + Strength modifier Bludgeoning + 4d8 + Strength modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - STR Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Multiattack (Flesh)

> This article is about the Multiattack action used by Flesh. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an action available to [Flesh](https://bg3.wiki/wiki/Flesh) that allows him to make two rapid fist strikes after going [Berserk](https://bg3.wiki/wiki/Berserk). He can also use this attack against [Paralysed](https://bg3.wiki/wiki/Paralysed) targets without being berserk.

## Description

Aim multiple attacks at a target. If you have gone [Berserk](https://bg3.wiki/wiki/Berserk_(condition)), the target is also knocked [Prone](https://bg3.wiki/wiki/Prone).

The target must be [Paralysed](https://bg3.wiki/wiki/Paralysed), or the flesh golem must be Berserk.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 8~64 + modifiers**: 4d8 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 4d8 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Melee: 1.5 m (5 ft)

In [Explorer](https://bg3.wiki/wiki/Explorer) difficulty, the damage is reduced to

Damage: 4~24 + modifiers2d6 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 2d6 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)

## Technical details

UIDs

`Target_Multiattack_FleshGolem`

Balanced difficulty version

`Target_Multiattack_FleshGolem_EasyMode`

Explorer version with reduced damage

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Flesh](https://bg3.wiki/wiki/Flesh)
