---
id: pseudopod-lash
title_en: Pseudopod Lash
section: features/actions
source_url: https://bg3.wiki/wiki/Pseudopod_Lash
source_revision: 331751
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee spell attacks
- Actions
- Sources of Acid damage
- Actions that push or pull
uids:
- Target_Tongue_Mimic
properties:
  Cost: Action
  'Damage: 6~21': 3d6 + 3 Acid
  Details:
  - Melee Spell Attack Roll
  - 'Range: 12 m (40 ft)'
  - 'Pulls: 6 m (20 ft)'
---

# Pseudopod Lash

**Pseudopod Lash** is a class action available to [Mimics](../../creatures/mimic.md).

## Description

Lash out with a tongue-like appendage to reduce the target's [Armour Class](../../core-rules/armour-class.md) by 2 and pull it 6 m (20 ft) closer.

The target can't be pulled if it is Huge in size.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~21**: 3d6 + 3 [Acid](../../core-rules/damage-types/acid.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - Range: 12 m (40 ft)
  - Pulls: 6 m (20 ft)

## Technical details

UID

`Target_Tongue_Mimic`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Acid

**[Acid](../../conditions/acid-condition.md)**

Duration: 2 turns

- Reduces [Armour Class](../../core-rules/armour-class.md) by 2.

## How to learn

Used by creatures: [Mimic](../../creatures/mimic.md)
