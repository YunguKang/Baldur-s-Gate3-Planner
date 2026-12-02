---
id: adhesive-whip
title_en: Adhesive Whip
section: features/actions
source_url: https://bg3.wiki/wiki/Adhesive_Whip
source_revision: 318051
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Bonus actions
- Actions that push or pull
uids:
- Target_ThornWhip_ShadowMound_ExtraRange
- Target_ThornWhip_ShadowMound
properties:
  Cost: Bonus Action
  Details:
  - DEX Save (Spell save DC)
  - 'Range: 15 m (50 ft)'
  - 'Pulls: 15 m (50 ft)'
  - 'Targets: 1 enemy at least 6 m (20 ft) away.'
---

# Adhesive Whip

**Adhesive Whip** is a class action available to the [Shadow-Cursed Shambling Mound](https://bg3.wiki/wiki/Shadow-Cursed_Shambling_Mound) that allows it to pull enemies closer towards it, in order to restrain and digest them.

## Description

Seize a target to drag it towards you and possibly make it fall [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 15 m (50 ft)
  - Pulls: 15 m (50 ft)
  - Targets: 1 enemy at least 6 m (20 ft) away.

## Technical details

UIDs

`Target_ThornWhip_ShadowMound_ExtraRange`

`Target_ThornWhip_ShadowMound`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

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

Used by creatures: [Shadow-Cursed Shambling Mound](https://bg3.wiki/wiki/Shadow-Cursed_Shambling_Mound)

## Notes

- The Shambling Mound has access to two versions of this ability which differ in range.
  - The shorter range version can target enemies between 6 m (20 ft) and 9 m (30 ft) away and pulls the target 9 m (30 ft) closer.
  - The longer range version can target enemies between 9 m (30 ft) and 15 m (50 ft) away and pulls the target 15 m (50 ft) closer.
  - The AI prioritizes using the longer range version.
