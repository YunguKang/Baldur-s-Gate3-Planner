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

> This article is about the grapple action used by Tentacles. For other uses, see [Grapple (disambiguation)](../../disambiguation/grapple-disambiguation.md).

**Grapple** is a [class action](../../core-rules/actions.md) available to [Tentacles](../../creatures/tentacle.md) that damages and incapacitates creatures within their reach. Tentacles will also use this action as an [Opportunity Attack](../passive/opportunity-attack.md).

## Description

Grapples a creature and deals 2d6 + Strength modifier [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24 + modifiers**: 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 2d6 [Psychic](../../core-rules/damage-types/psychic.md) (Per turn)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 2.5 m (8 ft)
  - Recharge: Per turn
  - [Concentration](../../core-rules/concentration.md)

## Technical details

UID

`Target_Grapple_NetherTentacle`

Spell flags

CannotRotate, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsConcentration](../../spells/technical/isconcentration-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md), IsSwarmAttack

## Condition: Grappled (Tentacle)

**[Grappled](../../conditions/grappled-tentacle.md)**

Duration: 3 turns

- At the start of each turn, the target makes a [Strength](../../core-rules/abilities/strength.md) [Saving Throw](../../core-rules/saving-throws.md) to attempt to free themselves. On a failed save, they take 2d6 [Psychic](../../core-rules/damage-types/psychic.md).

## Condition: Grappling

**[Grappling](../../conditions/grappling.md)**

- Affected entity has [Grappled](../../conditions/grappled.md) another creature. Cannot move while Grappling. Interrupted by receiving damage.

## How to learn

Used by creatures: [Tentacle](../../creatures/tentacle.md)

## Notes

- This action inflicts [Grappling](../../conditions/grappling.md) on the tentacle itself with a successful grapple. The condition expires when its victim ceases being [Grappled](../../conditions/grappled.md).
- This action breaks the target's [Concentration](../../core-rules/concentration.md) without a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).
