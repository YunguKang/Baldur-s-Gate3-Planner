---
id: infectious-bite-wolf-companion
title_en: Infectious Bite (Wolf Companion)
section: features/actions
source_url: https://bg3.wiki/wiki/Infectious_Bite_(Wolf_Companion)
source_revision: 419738
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Target_InfectiousBite_Wolf
properties:
  Cost: Action
  'Damage: 2~8 + modifiers': 2d4 + Dexterity modifier Necrotic
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Infectious Bite (Wolf Companion)

> This article is about the version of the attack used by Beast Master wolves. For the version used by rats, see [Infectious Bite (Rat)](infectious-bite-rat.md).

**Infectious Bite** is a [Wolf Companion](wolf-companion.md) action that replaces the standard [Bite](bite-wolf.md) action after level 5.

## Description

Bite a target and possibly turn it [Septic](../../conditions/septic.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~8 + modifiers**: 2d4 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_InfectiousBite_Wolf`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Septic

**[Septic](../../conditions/septic.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity has its [Constitution](../../core-rules/abilities/constitution.md) reduced by 1, and has [Disadvantage](../../core-rules/advantage.md) on Constitution [Saving Throws](../../core-rules/saving-throws.md)

## How to learn

Classes:

- Class level 5: [Beast Master](../../classes/subclasses/beast-master.md)

Used by creatures: [Lupus Major](../../creatures/lupus-major.md) and [Lupus Optumus](../../creatures/lupus-optumus.md)

## Bugs

- The description states that Septic is applied for 3 turns; it is only applied for 2.
