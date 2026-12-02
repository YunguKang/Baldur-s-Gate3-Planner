---
id: grapple-tentacle
title_en: Grapple (Tentacle)
section: features/actions
source_url: https://bg3.wiki/wiki/Grapple_(Tentacle)
source_revision: 448850
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Sources of Psychic damage
uids:
- Target_Grapple_NetherTentacle
properties:
  Cost: Action
  'Damage: 4~24 + modifiers': 2d6 + Strength modifier Bludgeoning + 2d6 Psychic (Per turn)
  Details:
  - Melee Unarmed Attack Roll
  - 'Range: 2.5 m (8 ft)'
  - 'Recharge: Per turn'
  - Concentration
---

# Grapple (Tentacle)

> This article is about the grapple action used by Tentacles. For other uses, see [Grapple (disambiguation)](https://bg3.wiki/wiki/Grapple_(disambiguation)).

**Grapple** is a [class action](https://bg3.wiki/wiki/Class_action) available to [Tentacles](https://bg3.wiki/wiki/Tentacle) that damages and incapacitates creatures within their reach. Tentacles will also use this action as an [Opportunity Attack](https://bg3.wiki/wiki/Opportunity_Attack).

## Description

Grapples a creature and deals 2d6 + Strength modifier [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 4~24 + modifiers**: 2d6 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 2d6 [Psychic](https://bg3.wiki/wiki/Psychic) (Per turn)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 2.5 m (8 ft)
  - Recharge: Per turn
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## Technical details

UID

`Target_Grapple_NetherTentacle`

Spell flags

CannotRotate, [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), IsSwarmAttack

## Condition: Grappled (Tentacle)

**[Grappled](https://bg3.wiki/wiki/Grappled_(Tentacle))**

Duration: 3 turns

- At the start of each turn, the target makes a [Strength](https://bg3.wiki/wiki/Strength) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to attempt to free themselves. On a failed save, they take 2d6 [Psychic](https://bg3.wiki/wiki/Psychic).

## Condition: Grappling

**[Grappling](https://bg3.wiki/wiki/Grappling)**

- Affected entity has [Grappled](https://bg3.wiki/wiki/Grappled) another creature. Cannot move while Grappling. Interrupted by receiving damage.

## How to learn

Used by creatures: [Tentacle](https://bg3.wiki/wiki/Tentacle)

## Notes

- This action inflicts [Grappling](https://bg3.wiki/wiki/Grappling) on the tentacle itself with a successful grapple. The condition expires when its victim ceases being [Grappled](https://bg3.wiki/wiki/Grappled).
- This action breaks the target's [Concentration](https://bg3.wiki/wiki/Concentration) without a [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).
