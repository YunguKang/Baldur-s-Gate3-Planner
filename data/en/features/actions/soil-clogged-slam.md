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

**Soil-Clogged Slam** is the basic attack available to [Earth Elementals](https://bg3.wiki/wiki/Earth_Elemental). It is an unarmed melee attack that can knock targets [Prone](https://bg3.wiki/wiki/Prone) which makes them susceptible to the Earth Elemental's [Multiattack](https://bg3.wiki/wiki/Multiattack_(Earth_Elemental)).

## Description

Punch a foe with a landslide's worth of force, leaving behind a residue of mud.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 3~13 + modifiers**: 2d6 + 1 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - AoE: 1 m (3 ft) Radius
  - Targets: All other creatures in the radius
  - Creates Area: Mud

## Technical details

UID

`Target_Slam_Elemental_Earth`

Spell flags

DisableBlood, [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## Area: Mud

**[Mud](https://bg3.wiki/wiki/Mud)**Duration: 2 turnsAoE: 1 m (3 ft) Radius Difficult terrain - [movement speed](https://bg3.wiki/wiki/Movement_speed) is halved. Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Difficult Terrain: Mud **[Difficult Terrain: Mud](https://bg3.wiki/wiki/Difficult_Terrain:_Mud)**Duration: Whilst on surface • [Movement speed](https://bg3.wiki/wiki/Movement_Speed) halved.

## How to learn

Used by creatures: [Earth Elemental](https://bg3.wiki/wiki/Earth_Elemental)

## Notes

- This ability is not a single target attack like the in-game tooltip might describe. It has a small 1 m (3 ft) radius area of effect and it can hit every target inside the AoE with a separate attack roll. This includes allies but not the elemental itself.
- There is no [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to avoid being knocked prone by this attack. If it hits, the target will get knocked prone (unless it is immune).
