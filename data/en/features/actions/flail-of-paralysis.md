---
id: flail-of-paralysis
title_en: Flail of Paralysis
section: features/actions
source_url: https://bg3.wiki/wiki/Flail_of_Paralysis
source_revision: 373780
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Melee weapon attacks
- Actions
uids:
- Target_Flail_Gnoll_Paralysis
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Flail of Paralysis

**Flail of Paralysis** is a weapon action that allows [Flind](../../creatures/flind.md) to deal [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage and possibly [Paralyse](../../conditions/paralysed.md) a creature.

## Description

Strike a creature with the Flail of Dread Skulls and possibly Paralyse it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Flail_Gnoll_Paralysis`

Spell flags

CanDualWield, [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Paralysed

**[Paralysed](../../conditions/paralysed.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity are always [critical hits](../../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](../../core-rules/advantage.md).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Used by creatures: [Flind](../../creatures/flind.md)
