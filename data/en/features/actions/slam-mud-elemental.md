---
id: slam-mud-elemental
title_en: Slam (Mud Elemental)
section: features/actions
source_url: https://bg3.wiki/wiki/Slam_(Mud_Elemental)
source_revision: 423281
source_lastmod: '2026-11-28T13:28:23Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_Slam_MudElemental
properties:
  Cost: Action
  'Damage: 2~8 + modifiers': 2d4 + Strength modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - DEX Save (DC 12)
  - 'Melee: 1.5 m (5 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Mud'
---

# Slam (Mud Elemental)

> This article is about the version of the attack used by Mud Elementals. For other uses, see [Slam (disambiguation)](https://bg3.wiki/wiki/Slam_(disambiguation)).

**Slam** is the basic attack used by [Mud Elementals](https://bg3.wiki/wiki/Mud_Elemental). It is an unarmed melee attack that coats the target in mud which makes it susceptible to the Mud Elemental's [Multiattack](multiattack-mud-elemental.md).

## Description

Slam into a foe and create a puddle of mud around the impact site.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~8 + modifiers**: 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)
  - Melee: 1.5 m (5 ft)
  - AoE: 2 m (7 ft) Radius
  - Creates Area: Mud

## Technical details

UID

`Target_Slam_MudElemental`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Muddy

**[Muddy](../../conditions/muddy.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Affect entity is covered in hardened mud and its [Movement Speed](../../core-rules/resources.md) is halved.
- [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), while the entity's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).
- [Immune](../../core-rules/resistances.md) to [Burning](../../conditions/burning.md) and [Wild Magic: Burning](../../conditions/wild-magic-burning-condition.md).
- [Resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.

## Area: Mud

**[Mud](../../core-rules/surfaces/mud.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved. Type: [Surface](../../core-rules/areas.md) Condition: Difficult Terrain: Mud **[Difficult Terrain: Mud](../../conditions/difficult-terrain-mud.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Used by creatures: [Mud Elemental](https://bg3.wiki/wiki/Mud_Elemental) and [Stoney](../../creatures/stoney.md)
