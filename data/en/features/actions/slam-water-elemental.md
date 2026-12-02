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

**Slam** is the basic attack used by [Water Elementals](https://bg3.wiki/wiki/Water_Elemental). It is an unarmed melee attack that [Chills](https://bg3.wiki/wiki/Chilled) the target which makes it susceptible to the Water Elemental's [Multiattack](https://bg3.wiki/wiki/Multiattack_(Water_Elemental)).

## Description

Slam into a foe and create a puddle of water around the impact site.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 3~13 + modifiers**: 1 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 2d6 [Cold](https://bg3.wiki/wiki/Cold)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - AoE: 1 m (3 ft) Radius
  - Targets: All other creatures in the radius
  - Creates Area: Water

## Technical details

UID

`Target_Slam_Elemental_Water`

Spell flags

DisableBlood, [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Chilled

**[Chilled](https://bg3.wiki/wiki/Chilled)**

Duration: 2 turns

- Affected entity is [vulnerable](https://bg3.wiki/wiki/Vulnerable) to [Cold](https://bg3.wiki/wiki/Cold) damage and [resistant](https://bg3.wiki/wiki/Resistant) to [Fire](https://bg3.wiki/wiki/Fire) damage.
- Applying [Wet](https://bg3.wiki/wiki/Wet) to a chilled entity will make it [Frozen](https://bg3.wiki/wiki/Frozen) for Duration: 1 turn.

## Area: Water

**[Water](https://bg3.wiki/wiki/Water_(surface))**AoE: 1 m (3 ft) Radius Douses unprotected flames. Can be electrified or frozen. Type: [Surface](https://bg3.wiki/wiki/Area#Surface)

## How to learn

Used by creatures: [Water Elemental](https://bg3.wiki/wiki/Water_Elemental)

## Notes

- This ability is not a single target attack like the in-game tooltip might describe. It has a small 1 m (3 ft) radius area of effect and it can hit every target inside the AoE with a separate attack roll. This includes allies but not the elemental itself.
- There is no [saving throw](https://bg3.wiki/wiki/Saving_throw) to avoid the [Chilled](https://bg3.wiki/wiki/Chilled) condition. As long as the attack hits, the condition will be applied.
