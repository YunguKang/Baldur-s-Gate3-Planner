---
id: multiattack-vampire
title_en: Multiattack (Vampire)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Vampire)
source_revision: 421176
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
uids:
- Target_LOW_Multiattack_Cazador
properties:
  Cost: Action
  'Damage: 4~16 + modifiers': 2d4 + Strength modifier Slashing + 2d4 + Strength modifier Slashing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Multiattack (Vampire)

> This article is about the Multiattack action used by Cazador. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an action available to [Cazador](../../creatures/cazador-szarr.md) that allows him to make two attacks against a target after entering his unarmed stance with [Enough, Wretches!](enough-wretches.md).

## Description

The target must be [Blood-Sapped](../../conditions/blood-sapped.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~16 + modifiers**: 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_LOW_Multiattack_Cazador`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Vampire](../../races/vampire.md)

## Notes

- This attack will benefit from [Ritual Sources](../../conditions/ritual-sources.md) or [Sinister Lord](../../conditions/sinister-lord.md) gaining between 1d10 [Necrotic](../../core-rules/damage-types/necrotic.md) and 7d10 [Necrotic](../../core-rules/damage-types/necrotic.md) bonus damage per hit.
- Despite the description, this attack can target anything and is not restricted to [Blood-Sapped](../../conditions/blood-sapped.md) targets.
