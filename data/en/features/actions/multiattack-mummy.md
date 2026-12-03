---
id: multiattack-mummy
title_en: Multiattack (Mummy)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Mummy)
source_revision: 421162
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Sources of Necrotic damage
- Bugs
uids:
- Target_Multiattack_Mummy
properties:
  Cost: Action
  'Damage: 10~60 + modifiers': 2d6 + Strength modifier Bludgeoning + 3d6 Necrotic + 2d6 + Strength modifier Bludgeoning + 3d6 Necrotic
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Frightened creature'
  - 'Recharge: Per turn'
---

# Multiattack (Mummy)

> This article is about the Multiattack action used by Mummies. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an action available to [Mummies](https://bg3.wiki/wiki/Mummy_(Race)) that allows them to deal damage twice to a target that is [Frightened](../../conditions/frightened.md).

## Description

Aim multiple attacks at a target that is [Frightened](../../conditions/frightened.md). Each one deals 2d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) and 3d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 10~60 + modifiers**: 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 3d6 [Necrotic](../../core-rules/damage-types/necrotic.md)+ 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 3d6 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Targets: [Frightened](../../conditions/frightened.md) creature
  - Recharge: Per turn

## Technical details

UID

`Target_Multiattack_Mummy`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Mummy Rot

**[Mummy Rot](../../conditions/mummy-rot.md)**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Your maximum hit points are reduced by 8. You cannot be healed.

## How to learn

Used by creatures: [Mummy](../../races/mummy.md)

## Notes

- Each hit has an independent saving throw to apply [Mummy Rot](../../conditions/mummy-rot.md).
- The target of this attack must be affected by the [Frightened](../../conditions/frightened.md) condition proper, not a similar effect in the [Frightened status group](../../conditions/technical/frightened-status-group.md).

## Bugs

- The tooltip for this attack incorrectly lists a Wisdom saving throw.
