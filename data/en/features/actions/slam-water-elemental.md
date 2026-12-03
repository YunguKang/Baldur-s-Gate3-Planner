---
id: slam-water-elemental
title_en: Slam (Water Elemental)
section: features/actions
source_url: https://bg3.wiki/wiki/Slam_(Water_Elemental)
source_revision: 423284
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Sources of Cold damage
uids:
- Target_Slam_Elemental_Water
properties:
  Cost: Action
  'Damage: 3~13 + modifiers': 1 + Strength modifier Bludgeoning + 2d6 Cold
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'AoE: 1 m (3 ft) Radius'
  - 'Targets: All other creatures in the radius'
  - 'Creates Area: Water'
---

# Slam (Water Elemental)

> This article is about the version of the attack used by Water Elementals. For other uses, see [Slam (disambiguation)](https://bg3.wiki/wiki/Slam_(disambiguation)).

**Slam** is the basic attack used by [Water Elementals](../../creatures/water-elemental.md). It is an unarmed melee attack that [Chills](../../conditions/chilled.md) the target which makes it susceptible to the Water Elemental's [Multiattack](multiattack-water-elemental.md).

## Description

Slam into a foe and create a puddle of water around the impact site.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~13 + modifiers**: 1 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 2d6 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - AoE: 1 m (3 ft) Radius
  - Targets: All other creatures in the radius
  - Creates Area: Water

## Technical details

UID

`Target_Slam_Elemental_Water`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Chilled

**[Chilled](../../conditions/chilled.md)**

Duration: 2 turns

- Affected entity is [vulnerable](../../core-rules/resistances.md) to [Cold](../../core-rules/damage-types/cold.md) damage and [resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.
- Applying [Wet](../../conditions/wet.md) to a chilled entity will make it [Frozen](../../conditions/frozen.md) for Duration: 1 turn.

## Area: Water

**[Water](../../core-rules/surfaces/water-surface.md)**AoE: 1 m (3 ft) Radius Douses unprotected flames. Can be electrified or frozen. Type: [Surface](../../core-rules/areas.md)

## How to learn

Used by creatures: [Water Elemental](../../creatures/water-elemental.md)

## Notes

- This ability is not a single target attack like the in-game tooltip might describe. It has a small 1 m (3 ft) radius area of effect and it can hit every target inside the AoE with a separate attack roll. This includes allies but not the elemental itself.
- There is no [saving throw](../../core-rules/saving-throws.md) to avoid the [Chilled](../../conditions/chilled.md) condition. As long as the attack hits, the condition will be applied.
