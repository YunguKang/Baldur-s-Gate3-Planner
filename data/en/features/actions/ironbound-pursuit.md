---
id: ironbound-pursuit
title_en: Ironbound Pursuit
section: features/actions
source_url: https://bg3.wiki/wiki/Ironbound_Pursuit
source_revision: 318018
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Bludgeoning damage
- Actions that push or pull
uids:
- Target_IronboundPursuit_RedCap
- Target_IronboundPursuit_RedCap_Hardcore
properties:
  Cost: Action
  'Damage: 3~24 + modifiers': 3d8 + Strength modifier Bludgeoning
  Details:
  - DEX Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
  - 'Pushes: 2 m (7 ft)'
---

# Ironbound Pursuit

**Ironbound Pursuit** is a melee class action used by [Redcaps](https://bg3.wiki/wiki/Redcap).

## Description

Launch a flying kick that pushes the target back 2 m (7 ft) and knocks it [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 3~24 + modifiers**: 3d8 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Melee: 1.5 m (5 ft)
  - Pushes: 2 m (7 ft)

## Technical details

UIDs

`Target_IronboundPursuit_RedCap`

Normal version which deals 3d8

`Target_IronboundPursuit_RedCap_Hardcore`

Tactician version which deals 3d10

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Redcap](https://bg3.wiki/wiki/Redcap)

## Notes

- On [Tactician](https://bg3.wiki/wiki/Tactician) difficulty, Ironbound Pursuit deals 3d10 + Strength [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) instead.
