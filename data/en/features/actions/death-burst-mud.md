---
id: death-burst-mud
title_en: Death Burst (Mud)
section: features/actions
source_url: https://bg3.wiki/wiki/Death_Burst_(Mud)
source_revision: 417599
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Force damage
uids:
- Shout_DeathBurst_Chosen_MudMephit
- Projectile_DeathBurst_Died_MudMephit
properties:
  Cost: Action
  'Damage: 6~36': 4d6 Force (If manually triggered) + 2d6 Force (If triggered on death)
  Details:
  - DEX Save (DC 13)
  - 'Range: Self'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Mud'
---

# Death Burst (Mud)

> This article is about the action to manually trigger the Mud Mephit's Death Burst. For the corresponding passive feature, see [Death Burst: Force](../passive/death-burst-force.md). For other variants of Death Burst, see [Death Burst](../passive/death-burst.md).

**Death Burst** is a [Mud Mephit](../../creatures/mud-mephit.md) action. The Mud Mephit explodes, dealing 4d6 [Force](../../core-rules/damage-types/force.md)*[See Notes]* damage to nearby creatures and covering the surrounding area in mud. This explosion is also triggered if the mephit dies any other way but deals half damage.

## Description

Explode in a burst of sticky mud. It dries instantly on any nearby creatures not made of mud, [Restraining](../../conditions/muddy.md) and hurting them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~36**: 4d6 [Force](../../core-rules/damage-types/force.md) (If manually triggered)+ 2d6 [Force](../../core-rules/damage-types/force.md) (If triggered on death)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)
  - Range: Self
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Mud

## Technical details

UIDs

`Shout_DeathBurst_Chosen_MudMephit`

Action to trigger the explosion

`Projectile_DeathBurst_Died_MudMephit`

Explosion triggered by the action

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsTrap](../../spells/technical/istrap-spell-flag.md)

## Condition: Muddy

**[Muddy](../../conditions/muddy.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Affect entity is covered in hardened mud and its [Movement Speed](../../core-rules/resources.md) is halved.
- [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), while the entity's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).
- [Immune](../../core-rules/resistances.md) to [Burning](../../conditions/burning.md) and [Wild Magic: Burning](../../conditions/wild-magic-burning-condition.md).
- [Resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.

## Area: Mud

**[Mud](../../core-rules/surfaces/mud.md)**Duration: 3 turnsAoE: 3 m (10 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved. Type: [Surface](../../core-rules/areas.md) Condition: Difficult Terrain: Mud **[Difficult Terrain: Mud](../../conditions/difficult-terrain-mud.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Used by creatures: [Mud Mephit](../../creatures/mud-mephit.md)

## Notes

- Manually triggering Death Burst with this action deals twice as much damage as being triggered on death with [Death Burst: Force](../passive/death-burst-force.md).
