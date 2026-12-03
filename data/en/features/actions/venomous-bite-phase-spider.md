---
id: venomous-bite-phase-spider
title_en: Venomous Bite (Phase Spider)
section: features/actions
source_url: https://bg3.wiki/wiki/Venomous_Bite_(Phase_Spider)
source_revision: 441586
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Constitution saving throws
- Actions
- Sources of Piercing damage
- Sources of Poison damage
- Bugs
uids:
- Target_Bite_PhaseSpider
properties:
  Cost: Action
  'Damage: 3~18 + modifiers': 1d6 + Dexterity modifier Piercing + 1d6 Poison + 1d6 Poison
  Details:
  - Attack Roll
  - 'CON Save (Spell save DC) (On Save: Negate 1d6 Poison damage.)'
  - 'Melee: 1.5 m (5 ft)'
---

# Venomous Bite (Phase Spider)

> See also: [Venomous Bite (disambiguation)](https://bg3.wiki/wiki/Venomous_Bite_(disambiguation))

**Venomous Bite** is an action available to [Phase Spiders](../../creatures/phase-spider-creature.md) that deals Poison and Piercing damage, and possibly Poisons the target as well.

## Description

Bite a target and possibly [Poison](../../conditions/poisoned.md) it.

Deals 1d4+2 [Piercing](../../core-rules/damage-types/piercing.md) damage and 1d4 [Poison](../../core-rules/damage-types/poison.md) damage, and possibly injects a venom that deals 1d4 [Poison](../../core-rules/damage-types/poison.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~18 + modifiers**: 1d6 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)+ 1d6 [Poison](../../core-rules/damage-types/poison.md)+ 1d6 [Poison](../../core-rules/damage-types/poison.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Negate 1d6 [Poison](../../core-rules/damage-types/poison.md) damage.)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Bite_PhaseSpider`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Poisoned

**[Poisoned](../../conditions/poisoned.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## How to learn

Used by creatures: [Phase Spider](https://bg3.wiki/wiki/Phase_Spider)

## Bugs

The description incorrectly states it deals 1d4+2 [Piercing](../../core-rules/damage-types/piercing.md) and 1d4 [Poison](../../core-rules/damage-types/poison.md) damage when it does 1d6 [Piercing](../../core-rules/damage-types/piercing.md) and 1d6 [Poison](../../core-rules/damage-types/poison.md) instead.
