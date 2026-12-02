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

**Smouldering Touch** is the basic attack used by [Fire Elementals](https://bg3.wiki/wiki/Fire_Elemental). It is an unarmed melee attack that [Burns](https://bg3.wiki/wiki/Burning) the target which makes it susceptible to the Fire Elemental's [Multiattack](https://bg3.wiki/wiki/Multiattack_(Fire_Elemental)).

## Description

Touch a foe with a heat like the bright core of a furnace, searing and [Burning](https://bg3.wiki/wiki/Burning) them.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~12**: 2d6 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - AoE: 1 m (3 ft) Radius
  - Targets: All other creatures in the radius
  - Creates Area: Fire

## Technical details

UID

`Target_SmolderingTouch_Elemental_Fire`

Spell flags

[IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag))

## Condition: Burning

**[Burning](https://bg3.wiki/wiki/Burning)**

Duration: 2 turns

- Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## Area: Fire

**[Fire](https://bg3.wiki/wiki/Fire_(surface))**Duration: 2 turnsAoE: 1 m (3 ft) Radius Deals 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn. Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Burning **[Burning](https://bg3.wiki/wiki/Burning)**Duration: 1 turn • Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## How to learn

Used by creatures: [Fire Elemental](https://bg3.wiki/wiki/Fire_Elemental)

## Notes

- This ability is not a single target attack like the in-game tooltip might describe. It has a small 1 m (3 ft) radius area of effect and it can hit every target inside the AoE with a separate attack roll. This includes allies but not the elemental itself.
- There is no saving throw to avoid the [Burning](https://bg3.wiki/wiki/Burning) effect. As long as the attack hits, the condition will be inflicted.
