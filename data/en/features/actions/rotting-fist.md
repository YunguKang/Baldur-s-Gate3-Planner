---
id: rotting-fist
title_en: Rotting Fist
section: features/actions
source_url: https://bg3.wiki/wiki/Rotting_Fist
source_revision: 382776
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Sources of Necrotic damage
- Bugs
uids:
- Target_Fist_Mummy
properties:
  Cost: Action
  'Damage: 5~30 + modifiers': 2d6 + Strength modifier Bludgeoning + 3d6 Necrotic
  Details:
  - Melee Unarmed Attack Roll
  - CON Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Rotting Fist

**Rotting Fist** is a class action available to [mummies](../../races/mummy.md). It deals 2d6+3 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) and 3d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage, and possibly causes [Mummy Rot](../../conditions/mummy-rot.md).

## Description

Drive your fist into a foe and possibly afflict them with [Mummy Rot](../../conditions/mummy-rot.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 5~30 + modifiers**: 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 3d6 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Fist_Mummy`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Mummy Rot

**[Mummy Rot](../../conditions/mummy-rot.md)**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Your maximum hit points are reduced by 8. You cannot be healed.

## How to learn

Used by creatures: [Ancient Servant](../../creatures/ancient-servant.md), [Mummy](../../races/mummy.md), [Mystic Carrion](../../creatures/mystic-carrion.md), and [Zara the Mummy](https://bg3.wiki/wiki/Zara_the_Mummy)

## Bugs

- The tooltip for this attack incorrectly lists a Wisdom saving throw.
