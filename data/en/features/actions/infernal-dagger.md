---
id: infernal-dagger
title_en: Infernal Dagger
section: features/actions
source_url: https://bg3.wiki/wiki/Infernal_Dagger
source_revision: 341245
source_lastmod: '2026-11-28T13:25:29Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Melee weapon attacks
- Actions
- Sources of Slashing damage
- Sources of Poison damage
uids:
- Target_InfernalDagger
properties:
  Cost: Action
  'Damage: 12~54': 2d4 + 6 Slashing + 2d10 Poison + 2d10 Poison (DC 17 Constitution Saving Throw to negate)
  Details:
  - Melee Weapon Attack Roll
  - CON Save (DC 17)
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# Infernal Dagger

**Infernal Dagger** is an action that [Yurgir](../../creatures/yurgir.md) uses to deal damage and [Poison](../../conditions/poisoned.md) his target.

## Description

Strike a fiendish blow that might [Poison](../../conditions/poisoned.md) the target and deal an additional 4d10 [Poison](../../core-rules/damage-types/poison.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 12~54**: 2d4 + 6 [Slashing](../../core-rules/damage-types/slashing.md)+ 2d10 [Poison](../../core-rules/damage-types/poison.md)+ 2d10 [Poison](../../core-rules/damage-types/poison.md) ([DC](../../core-rules/dice-rolls.md) 17 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to negate)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 17)
  - Range: Normal weapon range
  - Recharge: Per turn

## Technical details

UID

`Target_InfernalDagger`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), IsDefaultWeaponAction, [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Poisoned

**[Poisoned](../../conditions/poisoned.md)**

Duration: 2 turns

- Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## How to learn

Used by creatures: [Yurgir](../../creatures/yurgir.md)
