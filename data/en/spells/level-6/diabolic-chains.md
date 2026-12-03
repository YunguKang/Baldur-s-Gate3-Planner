---
id: diabolic-chains
title_en: Diabolic Chains
section: spells/level-6
source_url: https://bg3.wiki/wiki/Diabolic_Chains
source_revision: 449058
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Actions that push or pull
uids:
- Projectile_LOW_Raphael_LavaChains
properties:
  Cost: Action
  'Damage: 18~108': 6d6 Fire (Dexterity Saving Throw to halve) + 6d6 Fire (Dexterity Saving Throw to halve) + 6d6 Fire (Dexterity Saving Throw to halve)
  Details:
  - DEX Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'Pushes: 5 m (17 ft) (on failed Strength saving throw)'
  - 'Creates Area: Hellfire'
---

# Diabolic Chains

**Diabolic Chains** is a [level 6 evocation spell](../spells.md). This spell is available only to [Raphael](../../creatures/raphael.md), deals Hellfire damage and pushes back targets 5m. It cannot be learned by party members.

## Description

Spend 2 [souls](https://bg3.wiki/wiki/Soul_Charges_(condition)) you have consumed to lash out with 3 magmatic chains of Hellfire and possibly push the targets back 5 m (17 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 18~108**: 6d6 [Fire](../../core-rules/damage-types/fire.md) ([Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to halve)+ 6d6 [Fire](../../core-rules/damage-types/fire.md) ([Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to halve)+ 6d6 [Fire](../../core-rules/damage-types/fire.md) ([Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to halve)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)
  - Pushes: 5 m (17 ft) (on failed Strength saving throw)
  - Creates Area: Hellfire

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_LOW_Raphael_LavaChains`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Area: Hellfire

**[Hellfire](../../core-rules/surfaces/hellfire.md)**Duration: 1 turnAoE: 1 m (3 ft) Radius Deals 6d6 Fire damage per turn that ignores [Resistances](../../core-rules/resistances.md) and [Immunities](../../core-rules/resistances.md). Type: [Surface](../../core-rules/areas.md) Condition: Roiling Hellfire **[Roiling Hellfire](../../conditions/roiling-hellfire.md)**Duration: Whilst on surface • Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Raphael](../../creatures/raphael.md)

## Notes

- The pushback effect has a separate [Spell Save DC](../../core-rules/dice-rolls.md) [Strength](../../core-rules/abilities/strength.md) [Saving Throw](../../core-rules/saving-throws.md) to avoid it, even if the initial Dexterity saving throw was successful.
- [Evasion](../../features/passive/evasion.md) does not reduce the damage of this spell despite the fact that it uses a Dexterity saving throw.
- Uses two [Soul Charges](../../conditions/soul-charges.md).
