---
id: smouldering-touch
title_en: Smouldering Touch
section: features/actions
source_url: https://bg3.wiki/wiki/Smouldering_Touch
source_revision: 316633
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Fire damage
uids:
- Target_SmolderingTouch_Elemental_Fire
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Fire
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'AoE: 1 m (3 ft) Radius'
  - 'Targets: All other creatures in the radius'
  - 'Creates Area: Fire'
---

# Smouldering Touch

**Smouldering Touch** is the basic attack used by [Fire Elementals](../../creatures/fire-elemental.md). It is an unarmed melee attack that [Burns](../../conditions/burning.md) the target which makes it susceptible to the Fire Elemental's [Multiattack](multiattack-fire-elemental.md).

## Description

Touch a foe with a heat like the bright core of a furnace, searing and [Burning](../../conditions/burning.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - AoE: 1 m (3 ft) Radius
  - Targets: All other creatures in the radius
  - Creates Area: Fire

## Technical details

UID

`Target_SmolderingTouch_Elemental_Fire`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md)

## Condition: Burning

**[Burning](../../conditions/burning.md)**

Duration: 2 turns

- Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## Area: Fire

**[Fire](../../core-rules/surfaces/fire-surface.md)**Duration: 2 turnsAoE: 1 m (3 ft) Radius Deals 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Burning **[Burning](../../conditions/burning.md)**Duration: 1 turn • Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Fire Elemental](../../creatures/fire-elemental.md)

## Notes

- This ability is not a single target attack like the in-game tooltip might describe. It has a small 1 m (3 ft) radius area of effect and it can hit every target inside the AoE with a separate attack roll. This includes allies but not the elemental itself.
- There is no saving throw to avoid the [Burning](../../conditions/burning.md) effect. As long as the attack hits, the condition will be inflicted.
