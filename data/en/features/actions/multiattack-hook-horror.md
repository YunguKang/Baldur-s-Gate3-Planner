---
id: multiattack-hook-horror
title_en: Multiattack (Hook Horror)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Hook_Horror)
source_revision: 421159
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Constitution saving throws
- Melee unarmed attacks
- Actions
- Sources of Piercing damage
uids:
- Target_Multiattack_HookHorror
properties:
  Cost: Action
  'Damage: 4~24 + modifiers': 2d6 + Strength modifier Piercing + 2d6 + Strength modifier Piercing
  Details:
  - Melee Unarmed Attack Roll
  - CON Save (Spell save DC)
  - 'Range: 3 m (10 ft)'
  - 'Recharge: Per turn'
---

# Multiattack (Hook Horror)

> This article is about the Multiattack action used by Hook Horrors. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is a class action that allows a [Hook Horror](https://bg3.wiki/wiki/Hook_Horror) to hit a prone enemy twice.

## Description

Aim two attacks at a [Prone](../../conditions/prone.md) target and possibly make it [Bleed](../../conditions/bleeding.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24 + modifiers**: 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)+ 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 3 m (10 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_Multiattack_HookHorror`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Used by creatures: [Hook Horror](https://bg3.wiki/wiki/Hook_Horror)

## Notes

- Both hits have a separate saving throw to apply [Bleeding](../../conditions/bleeding.md).
