---
id: maiming-pinch
title_en: Maiming Pinch
section: features/actions
source_url: https://bg3.wiki/wiki/Maiming_Pinch
source_revision: 291641
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
- Sources of Piercing damage
uids:
- Target_CripplingPinch_Crab_Summon
properties:
  Cost: Action
  'Damage: 2~5': 1 Slashing + 1d4 Piercing (Per turn)
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Maiming Pinch

**Maiming Pinch** is a [Find Familiar: Crab](../../spells/level-1/find-familiar-crab.md) action. It is a claw attack that deals slashing and piercing damage and hinders the target's movement speed briefly.

## Description

Attack a creature's feet and inflict [Pinched](../../conditions/pinched.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~5**: 1 [Slashing](../../core-rules/damage-types/slashing.md)+ 1d4 [Piercing](../../core-rules/damage-types/piercing.md) (Per turn)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_CripplingPinch_Crab_Summon`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Pinched

**[Pinched](../../conditions/pinched.md)**

Duration: 2 turns

- Take 1d4 [Piercing](../../core-rules/damage-types/piercing.md) damage at the beginning of each turn and [Movement Speed](../../core-rules/resources.md) is reduced by 3 m (10 ft).

## How to learn

Used by creatures: [Conjured Crab](../../creatures/conjured-crab.md)
