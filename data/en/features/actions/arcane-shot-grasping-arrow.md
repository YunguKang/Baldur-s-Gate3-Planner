---
id: arcane-shot-grasping-arrow
title_en: 'Arcane Shot: Grasping Arrow'
section: features/actions
source_url: https://bg3.wiki/wiki/Arcane_Shot:_Grasping_Arrow
source_revision: 416034
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Strength saving throws
- Ranged weapon attacks
- Actions
- Sources of Poison damage
- Sources of Slashing damage
- Bugs
- Patch 8 content
uids:
- Projectile_ArcaneShot_GraspingArrow
properties:
  Cost: Action
  Cost on hit: Arcane Arrow
  'Damage: 4~24': Normal weapon damage + 2d6 Poison + 2d6 Slashing (Per turn when moving)
  Details:
  - Ranged Weapon Attack Roll
  - STR Save (Spell save DC)
  - 'Range: Normal weapon range'
---

# Arcane Shot: Grasping Arrow

**Arcane Shot: Grasping Arrow** is a special arcane arrow attack available to [Arcane Archers](https://bg3.wiki/wiki/Arcane_Archer) which deals an extra 2d6 [Poison](https://bg3.wiki/wiki/Poison) damage and hinders the target's movement.

## Description

Deal an additional 2d6 [Poison](https://bg3.wiki/wiki/Poison) damage. Affected entity's movement speed is reduced by 3 m (10 ft) and it will take 2d6 [Slashing](https://bg3.wiki/wiki/Slashing) damage when it moves.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Arcane Arrow](https://bg3.wiki/wiki/Arcane_Arrow)
- **Damage: 4~24**: Normal weapon damage+ 2d6 [Poison](https://bg3.wiki/wiki/Poison)+ 2d6 [Slashing](https://bg3.wiki/wiki/Slashing) (Per turn when moving)
- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: Normal weapon range

## Technical details

UID

`Projectile_ArcaneShot_GraspingArrow`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Grasping Arrow: Entangled

**[Grasping Arrow: Entangled](https://bg3.wiki/wiki/Grasping_Arrow:_Entangled)**

Duration: 10 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity will take 2d6 [Slashing](https://bg3.wiki/wiki/Slashing) damage when it moves, and its [movement speed](https://bg3.wiki/wiki/Movement_speed) is reduced by 3 m (10 ft).

## How to learn

Classes:

- Class level 3: [Arcane Archer](https://bg3.wiki/wiki/Arcane_Archer)

## Bugs

- Due to an incorrectly used `DamageBonus` function, the bonus damage that Arcane Shots deliver on striking an enemy is not doubled on a [critical hit](https://bg3.wiki/wiki/Critical_hit).
