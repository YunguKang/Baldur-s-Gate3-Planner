---
id: soil-clogged-slam
title_en: Soil-Clogged Slam
section: features/actions
source_url: https://bg3.wiki/wiki/Soil-Clogged_Slam
source_revision: 316634
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_Slam_Elemental_Earth
properties:
  Cost: Action
  'Damage: 3~13 + modifiers': 2d6 + 1 + Strength modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'AoE: 1 m (3 ft) Radius'
  - 'Targets: All other creatures in the radius'
  - 'Creates Area: Mud'
---

# Soil-Clogged Slam

**Soil-Clogged Slam** is the basic attack available to [Earth Elementals](../../creatures/earth-elemental.md). It is an unarmed melee attack that can knock targets [Prone](../../conditions/prone.md) which makes them susceptible to the Earth Elemental's [Multiattack](multiattack-earth-elemental.md).

## Description

Punch a foe with a landslide's worth of force, leaving behind a residue of mud.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~13 + modifiers**: 2d6 + 1 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - AoE: 1 m (3 ft) Radius
  - Targets: All other creatures in the radius
  - Creates Area: Mud

## Technical details

UID

`Target_Slam_Elemental_Earth`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## Area: Mud

**[Mud](../../core-rules/surfaces/mud.md)**Duration: 2 turnsAoE: 1 m (3 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved. Type: [Surface](../../core-rules/areas.md) Condition: Difficult Terrain: Mud **[Difficult Terrain: Mud](../../conditions/difficult-terrain-mud.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Used by creatures: [Earth Elemental](../../creatures/earth-elemental.md)

## Notes

- This ability is not a single target attack like the in-game tooltip might describe. It has a small 1 m (3 ft) radius area of effect and it can hit every target inside the AoE with a separate attack roll. This includes allies but not the elemental itself.
- There is no [Saving Throw](../../core-rules/saving-throws.md) to avoid being knocked prone by this attack. If it hits, the target will get knocked prone (unless it is immune).
