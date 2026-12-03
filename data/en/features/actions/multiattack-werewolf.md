---
id: multiattack-werewolf
title_en: Multiattack (Werewolf)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Werewolf)
source_revision: 421180
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
uids:
- Target_Multiattack_Werewolf
properties:
  Cost: Action
  'Damage: 6~36 + modifiers': 3d6 + Strength modifier Slashing + 3d6 + Strength modifier Slashing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Creature below 60% HP or that is Infected'
  - 'Recharge: Per turn'
---

# Multiattack (Werewolf)

> This article is about the Multiattack action used by werewolves. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is a class action that allows [werewolves](../../races/werewolf.md) to make two rapid claw attacks against a wounded or infected target.

## Description

Rake your claws across a foe. The target must have less than 60% of its [hit points](https://bg3.wiki/wiki/Hit_Point).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~36 + modifiers**: 3d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 3d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Targets: Creature below 60% HP or that is [Infected](../../conditions/infected.md)
  - Recharge: Per turn

## Technical details

UID

`Target_Multiattack_Werewolf`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Granted by features:

- [Multiattack: Wounded](../passive/multiattack-wounded-werewolf.md)

Used by creatures: [Gheris Hhune](../../creatures/gheris-hhune.md) and [Werewolf](../../races/werewolf.md)

## Notes

- Despite the description of [Multiattack: Wounded](../passive/multiattack-wounded-werewolf.md), this attack does not work against [Prone](../../conditions/prone.md) targets.
