---
id: igniting-spark
title_en: Igniting Spark
section: spells/level-4
source_url: https://bg3.wiki/wiki/Igniting_Spark
source_revision: 280006
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Evocation spells
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Projectile_LOW_Raphael_DancingFlame
properties:
  Cost: Action
  'Damage: 6~36': 6d6 Fire (Dexterity Saving Throw to halve)
  Details:
  - DEX Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Hellfire'
---

# Igniting Spark

**Igniting Spark** is a [level 4 evocation spell](../spells.md). This spell is available only to [Raphael](../../creatures/raphael.md), and deals fire damage and creates a [Hellfire](../../core-rules/surfaces/hellfire.md) surface for one turn. It can also be used as a [Bonus Action](../../core-rules/resources.md) when expending a soul charge. It cannot be learned by party members.

## Description

Launch a mote of infernal flame to set a target alight and [Burn](../../conditions/burning.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~36**: 6d6 [Fire](../../core-rules/damage-types/fire.md) ([Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to halve)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)
  - Creates Area: Hellfire

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_LOW_Raphael_DancingFlame`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Burning

**[Burning](../../conditions/burning.md)**

Duration: 2 turns

- Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## Area: Hellfire

**[Hellfire](../../core-rules/surfaces/hellfire.md)**Duration: 2 turnsAoE: 1 m (3 ft) Radius Deals 6d6 Fire damage per turn that ignores [Resistances](../../core-rules/resistances.md) and [Immunities](../../core-rules/resistances.md). Type: [Surface](../../core-rules/areas.md) Condition: Roiling Hellfire **[Roiling Hellfire](../../conditions/roiling-hellfire.md)**Duration: Whilst on surface • Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Raphael](../../creatures/raphael.md)

## Notes

- Raphael may also spend one [Soul Charge](../../conditions/soul-charges.md) and cast this spell as a [Bonus Action](../../core-rules/resources.md).
