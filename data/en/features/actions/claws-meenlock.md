---
id: claws-meenlock
title_en: Claws (Meenlock)
section: features/actions
source_url: https://bg3.wiki/wiki/Claws_(Meenlock)
source_revision: 417119
source_lastmod: '2026-11-28T13:28:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Slashing damage
uids:
- Target_Claws_Meenlock
- Target_Claws_Meenlock_Variation
properties:
  Cost: Action
  'Damage: 3~12 + modifiers': 3d4 + Strength modifier Slashing
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Claws (Meenlock)

> This article is about the version of the ability used by meenlocks. For other uses, see [Claws (disambiguation)](https://bg3.wiki/wiki/Claws_(disambiguation)).

**Claws** is the basic attack available to [meenlocks](../../races/meenlock.md). It is an unarmed melee attack that deals slashing damage and potentially paralyses the target.

## Description

Lash out with venomous claw to [Paralyse](../../conditions/paralysed.md) your target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~12 + modifiers**: 3d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UIDs

`Target_Claws_Meenlock`

`Target_Claws_Meenlock_Variation`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Paralysed

**[Paralysed](../../conditions/paralysed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 17)

- Affected entity can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity are always [critical hits](../../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](../../core-rules/advantage.md).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Used by creatures: [Meenlock](../../races/meenlock.md)
