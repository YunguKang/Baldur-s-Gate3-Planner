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

**Arcane Shot: Enfeebling Arrow** is a special arcane arrow attack available to [Arcane Archers](../../classes/subclasses/arcane-archer.md) which deals an extra 2d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage and possibly weakens the target.

## Description

Use Necromatic magic to deal an additional 2d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage. Target must succeed a [Saving Throw](../../core-rules/saving-throws.md) or become [Feeble](../../conditions/feeble.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Arcane Arrow](../other/arcane-arrow.md)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range

## Technical details

UID

`Projectile_ArcaneShot_EnfeeblingArrow`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Feeble

**[Feeble](../../conditions/feeble.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Deal only half damage with weapon attacks that use [Strength](../../core-rules/abilities/strength.md). At the end of each turn, the affected creature can make a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to end this condition.

## How to learn

Classes:

- Class level 3: [Arcane Archer](../../classes/subclasses/arcane-archer.md)

## Notes

- This version of Feeble does not have a saving throw at the end of the turn, and it loses duration at the beginning of the round.

## Bugs

- Due to an incorrectly used `DamageBonus` function, the bonus damage that Arcane Shots deliver on striking an enemy is not doubled on a [critical hit](../../core-rules/critical-hit.md).
