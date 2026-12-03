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

**Arcane Shot: Grasping Arrow** is a special arcane arrow attack available to [Arcane Archers](../../classes/subclasses/arcane-archer.md) which deals an extra 2d6 [Poison](../../core-rules/damage-types/poison.md) damage and hinders the target's movement.

## Description

Deal an additional 2d6 [Poison](../../core-rules/damage-types/poison.md) damage. Affected entity's movement speed is reduced by 3 m (10 ft) and it will take 2d6 [Slashing](../../core-rules/damage-types/slashing.md) damage when it moves.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Arcane Arrow](../other/arcane-arrow.md)
- **Damage: 4~24**: Normal weapon damage+ 2d6 [Poison](../../core-rules/damage-types/poison.md)+ 2d6 [Slashing](../../core-rules/damage-types/slashing.md) (Per turn when moving)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range

## Technical details

UID

`Projectile_ArcaneShot_GraspingArrow`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Grasping Arrow: Entangled

**[Grasping Arrow: Entangled](../../conditions/grasping-arrow-entangled.md)**

Duration: 10 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity will take 2d6 [Slashing](../../core-rules/damage-types/slashing.md) damage when it moves, and its [movement speed](../../core-rules/resources.md) is reduced by 3 m (10 ft).

## How to learn

Classes:

- Class level 3: [Arcane Archer](../../classes/subclasses/arcane-archer.md)

## Bugs

- Due to an incorrectly used `DamageBonus` function, the bonus damage that Arcane Shots deliver on striking an enemy is not doubled on a [critical hit](../../core-rules/critical-hit.md).
