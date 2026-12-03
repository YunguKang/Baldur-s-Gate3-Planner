---
id: multiattack-harpy
title_en: Multiattack (Harpy)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Harpy)
source_revision: 441059
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
uids:
- Target_Multiattack_Harpy
- Target_Multiattack_Harpy_Hardcore
properties:
  Cost: Action
  'Damage: 4~24 + modifiers': 2d6 + Strength modifier Slashing + 2d6 + Strength modifier Slashing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Lured creature'
  - 'Recharge: Per turn'
---

# Multiattack (Harpy)

> This article is about the Multiattack action used by Harpies. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an action available to [Harpies](../../creatures/harpy-creature.md) that allows them to attack a enemy enchanted by a [Luring Song](luring-song.md) twice with one action. This attack does double damage on [Tactician](../../core-rules/difficulty.md) difficulty.

## Description

Aim two attacks at a [Lured](../../conditions/lured.md) creature.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24 + modifiers**: 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Targets: [Lured](../../conditions/lured.md) creature
  - Recharge: Per turn

On Tactician difficulty, the damage is increased to:

Damage: 8~48 + modifiers4d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 4d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)

## Technical details

UIDs

`Target_Multiattack_Harpy`

Balanced version with 2d6 base damage

`Target_Multiattack_Harpy_Hardcore`

Tactician version with 4d6 base damage

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Harpy](../../races/harpy.md)
