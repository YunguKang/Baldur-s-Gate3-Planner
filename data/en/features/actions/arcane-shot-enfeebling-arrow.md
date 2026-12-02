---
id: arcane-shot-enfeebling-arrow
title_en: 'Arcane Shot: Enfeebling Arrow'
section: features/actions
source_url: https://bg3.wiki/wiki/Arcane_Shot:_Enfeebling_Arrow
source_revision: 416033
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Ranged weapon attacks
- Actions
- Sources of Necrotic damage
- Bugs
- Patch 8 content
uids:
- Projectile_ArcaneShot_EnfeeblingArrow
properties:
  Cost: Action
  Cost on hit: Arcane Arrow
  'Damage: 2~12': Normal weapon damage + 2d6 Necrotic
  Details:
  - Ranged Weapon Attack Roll
  - CON Save (Spell save DC)
  - 'Range: Normal weapon range'
---

# Arcane Shot: Enfeebling Arrow

**Arcane Shot: Enfeebling Arrow** is a special arcane arrow attack available to [Arcane Archers](https://bg3.wiki/wiki/Arcane_Archer) which deals an extra 2d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage and possibly weakens the target.

## Description

Use Necromatic magic to deal an additional 2d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage. Target must succeed a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or become [Feeble](https://bg3.wiki/wiki/Feeble).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Arcane Arrow](https://bg3.wiki/wiki/Arcane_Arrow)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: Normal weapon range

## Technical details

UID

`Projectile_ArcaneShot_EnfeeblingArrow`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Feeble

**[Feeble](https://bg3.wiki/wiki/Feeble)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Deal only half damage with weapon attacks that use [Strength](https://bg3.wiki/wiki/Strength). At the end of each turn, the affected creature can make a [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to end this condition.

## How to learn

Classes:

- Class level 3: [Arcane Archer](https://bg3.wiki/wiki/Arcane_Archer)

## Notes

- This version of Feeble does not have a saving throw at the end of the turn, and it loses duration at the beginning of the round.

## Bugs

- Due to an incorrectly used `DamageBonus` function, the bonus damage that Arcane Shots deliver on striking an enemy is not doubled on a [critical hit](https://bg3.wiki/wiki/Critical_hit).
