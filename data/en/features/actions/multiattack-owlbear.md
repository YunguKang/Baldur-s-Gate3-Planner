---
id: multiattack-owlbear
title_en: Multiattack (Owlbear)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Owlbear)
source_revision: 421163
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
- Sources of Piercing damage
- Actions that push or pull
uids:
- Target_Multiattack_Owlbear
properties:
  Cost: Action
  'Damage: 3~26 + modifiers': 2d8 + Strength modifier Slashing + 1d10 + Strength modifier Piercing
  Details:
  - Melee Unarmed Attack Roll
  - STR Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
  - 'Pushes: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Multiattack (Owlbear)

> This article is about the Multiattack action used by Owlbears. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an action that allows an [Owlbear](https://bg3.wiki/wiki/Owlbear) to hit an enemy twice after entering a [Rage](https://bg3.wiki/wiki/Owlbear%27s_Rage). This attack is exclusive to Owlbear creatures and not available to [druids](https://bg3.wiki/wiki/Druid) in [Wild Shape: Owlbear](https://bg3.wiki/wiki/Wild_Shape:_Owlbear) form.

## Description

Aim multiple attacks at a target. If the second attack hits, the target is pushed back 1.5 m (5 ft) and knocked [Prone](https://bg3.wiki/wiki/Prone).

Owlbear must be under the effects of [Owlbear's Rage](https://bg3.wiki/wiki/Owlbear%27s_Rage).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 3~26 + modifiers**: 2d8 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Slashing](https://bg3.wiki/wiki/Slashing)+ 1d10 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Piercing](https://bg3.wiki/wiki/Piercing)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Melee: 1.5 m (5 ft)
  - Pushes: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_Multiattack_Owlbear`

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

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

Used by creatures: [Owlbear](https://bg3.wiki/wiki/Owlbear)
