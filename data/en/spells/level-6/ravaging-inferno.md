---
id: ravaging-inferno
title_en: Ravaging Inferno
section: spells/level-6
source_url: https://bg3.wiki/wiki/Ravaging_Inferno
source_revision: 438300
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 6 Spells
- Evocation spells
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Projectile_LOW_Raphael_HellfireOrb
properties:
  Cost: Action
  'Damage: 20~120': 20d6 Fire (Conditional)
  Details:
  - Attack Roll
  - 'DEX Save (DC 15) (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Creates Area: Hellfire'
  - 'Recharge: Per turn'
---

# Ravaging Inferno

**Ravaging Inferno** is a [level 6 evocation spell](../spells.md). This spell is available only to [Raphael](../../creatures/raphael.md), deals fire damage and creates a [Hellfire](../../core-rules/surfaces/hellfire.md) Surface for one turn. It cannot be learned by party members.

## Description

Spend 2 [souls](https://bg3.wiki/wiki/Soul_Charges_(condition)) to hurl an exploding ball of [Hellfire](../../conditions/roiling-hellfire.md) that damages all nearby creatures and objects.

Hellfire burns with more fervour than any mortal flame, ignoring [Resistance](../../core-rules/resistances.md) and [Immunity](../../core-rules/resistances.md) to Fire damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 20~120**: 20d6 [Fire](../../core-rules/damage-types/fire.md) (Conditional)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 4 m (13 ft) Radius
  - Creates Area: Hellfire
  - Recharge: Per turn

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_LOW_Raphael_HellfireOrb`

Spell flags

[CanAreaDamageEvade](../technical/canareadamageevade-spell-flag.md), [HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Area: Hellfire

**[Hellfire](../../core-rules/surfaces/hellfire.md)**Duration: 1 turnAoE: 1 m (3 ft) UNKNOWN SHAPE Deals 6d6 Fire damage per turn that ignores [Resistances](../../core-rules/resistances.md) and [Immunities](../../core-rules/resistances.md). Type: [Surface](../../core-rules/areas.md) Condition: Roiling Hellfire **[Roiling Hellfire](../../conditions/roiling-hellfire.md)**Duration: Whilst on surface • Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Raphael](../../creatures/raphael.md)

## Notes

- Uses two [Soul Charges](../../conditions/soul-charges.md).
