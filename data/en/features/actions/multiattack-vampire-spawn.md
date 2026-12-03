---
id: multiattack-vampire-spawn
title_en: Multiattack (Vampire Spawn)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Vampire_Spawn)
source_revision: 421177
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
uids:
- Target_LOW_Vampire_Multiattack_NoAstarion_Spawn
properties:
  Cost: Action
  'Damage: 4~16 + modifiers': 2d4 + Strength modifier Slashing + 2d4 + Strength modifier Slashing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Creature with 6+ turns of Blood-Sapped or below 50% HP'
  - 'Recharge: Per turn'
---

# Multiattack (Vampire Spawn)

> This article is about the Multiattack action used by vampire spawn. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an action available to [Vampire Spawns](https://bg3.wiki/wiki/Vampire_Spawn) that allows them to make two attacks against a target that is [Blood-Sapped](../../conditions/blood-sapped.md) or below 50% [hit points](../../core-rules/hit-points.md).

## Description

Aim multiple attacks at a target. Each attack deals 2d4 [Slashing](../../core-rules/damage-types/slashing.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~16 + modifiers**: 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Targets: Creature with 6+ turns of [Blood-Sapped](../../conditions/blood-sapped.md) or below 50% HP
  - Recharge: Per turn

## Technical details

UID

`Target_LOW_Vampire_Multiattack_NoAstarion_Spawn`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Vampire Spawn](https://bg3.wiki/wiki/Vampire_Spawn)

## Notes

- This attack cannot target [Astarion](../../creatures/astarion.md). Against Astarion, vampire spawn are limited to using their basic [Claws](claws-action.md) attack which does non-lethal damage to him.
