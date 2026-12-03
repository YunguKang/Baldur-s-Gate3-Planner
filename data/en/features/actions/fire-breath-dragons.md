---
id: fire-breath-dragons
title_en: Fire Breath (Dragons)
section: features/actions
source_url: https://bg3.wiki/wiki/Fire_Breath_(Dragons)
source_revision: 418510
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Projectile_Fireball_Dragon
- Projectile_FireballRetaliate_Dragon
properties:
  Cost: Action
  'Damage: 14~84': 14d6 Fire
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: 30 m (100 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Recharge: Per turn'
---

# Fire Breath (Dragons)

> This article is about the fire breath attack used by dragons. For other uses, see [Fire Breath (disambiguation)](../../disambiguation/fire-breath-disambiguation.md).

**Fire Breath** is a unique class action available to [Qudenos](../../creatures/qudenos.md) and the [Dominated Red Dragon](../../creatures/dominated-red-dragon.md). This can be also used as a reaction to being attacked, while the condition [Legendary Action: Draconic Fury](../../conditions/legendary-action-draconic-fury-condition.md) is active.

## Description

Shoot a bright flame from your fingers that explodes upon contact, torching everything in your vicinity.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 14~84**: 14d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: 30 m (100 ft)
  - AoE: 6 m (20 ft) Radius
  - Recharge: Per turn

## Technical details

UIDs

`Projectile_Fireball_Dragon`

Version used as an action

`Projectile_FireballRetaliate_Dragon`

Version cast as a reaction

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), RangeIgnoreSourceBounds, RangeIgnoreTargetBounds, [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Burning

**[Burning](../../conditions/burning.md)**

Duration: 2 turns

- Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Qudenos](../../creatures/qudenos.md) and [Dominated Red Dragon](../../creatures/dominated-red-dragon.md)

## Notes

- This action can only be used against targets that are at least 6 m (20 ft) away.
