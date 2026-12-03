---
id: razor-claw
title_en: Razor Claw
section: features/actions
source_url: https://bg3.wiki/wiki/Razor_Claw
source_revision: 313739
source_lastmod: '2026-11-28T13:28:07Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Damage Rider As Source
- Class actions
- Actions
- Sources of Slashing damage
uids:
- Target_LOW_HagSurvivor_Claw
properties:
  Cost: Action
  'Damage: 4~16 + modifiers': 4d4 + Dexterity modifier Slashing
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Razor Claw

**Razor Claw** is an [Armoured Crab](../../creatures/armoured-crab.md) class action. Crabs use this ability to deal slashing damage to foes.

## Description

Clamp your pincers upon a foe and possibly inflict [Bleeding](../../conditions/bleeding.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~16 + modifiers**: 4d4 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_LOW_HagSurvivor_Claw`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Used by creatures: [Armoured Crab](../../creatures/armoured-crab.md)
