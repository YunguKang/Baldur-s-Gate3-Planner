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

> This article is about the action to manually trigger the Mud Mephit's Death Burst. For the corresponding passive feature, see [Death Burst: Force](https://bg3.wiki/wiki/Death_Burst:_Force). For other variants of Death Burst, see [Death Burst](https://bg3.wiki/wiki/Death_Burst).

**Death Burst** is a [Mud Mephit](https://bg3.wiki/wiki/Mud_Mephit) action. The Mud Mephit explodes, dealing 4d6 [Force](https://bg3.wiki/wiki/Force)*[See Notes]* damage to nearby creatures and covering the surrounding area in mud. This explosion is also triggered if the mephit dies any other way but deals half damage.

## Description

Explode in a burst of sticky mud. It dries instantly on any nearby creatures not made of mud, [Restraining](https://bg3.wiki/wiki/Muddy) and hurting them.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 6~36**: 4d6 [Force](https://bg3.wiki/wiki/Force) (If manually triggered)+ 2d6 [Force](https://bg3.wiki/wiki/Force) (If triggered on death)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)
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

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [IsTrap](https://bg3.wiki/wiki/IsTrap_(spell_flag))

## Condition: Muddy

**[Muddy](https://bg3.wiki/wiki/Muddy)**

Duration: 2 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Affect entity is covered in hardened mud and its [Movement Speed](https://bg3.wiki/wiki/Movement_Speed) is halved.
- [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) against it have [Advantage](https://bg3.wiki/wiki/Advantage), while the entity's Attack Rolls and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) have [Disadvantage](https://bg3.wiki/wiki/Disadvantage).
- [Immune](https://bg3.wiki/wiki/Immune) to [Burning](https://bg3.wiki/wiki/Burning) and [Wild Magic: Burning](https://bg3.wiki/wiki/Wild_Magic:_Burning_(condition)).
- [Resistant](https://bg3.wiki/wiki/Resistant) to [Fire](https://bg3.wiki/wiki/Fire) damage.

## Area: Mud

**[Mud](https://bg3.wiki/wiki/Mud)**Duration: 3 turnsAoE: 3 m (10 ft) Radius Difficult terrain - [movement speed](https://bg3.wiki/wiki/Movement_speed) is halved. Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Difficult Terrain: Mud **[Difficult Terrain: Mud](https://bg3.wiki/wiki/Difficult_Terrain:_Mud)**Duration: Whilst on surface • [Movement speed](https://bg3.wiki/wiki/Movement_Speed) halved.

## How to learn

Used by creatures: [Mud Mephit](https://bg3.wiki/wiki/Mud_Mephit)

## Notes

- Manually triggering Death Burst with this action deals twice as much damage as being triggered on death with [Death Burst: Force](https://bg3.wiki/wiki/Death_Burst:_Force).
