---
id: throw-stone-kobold
title_en: Throw Stone (Kobold)
section: features/actions
source_url: https://bg3.wiki/wiki/Throw_Stone_(Kobold)
source_revision: 424206
source_lastmod: '2026-11-28T13:27:46Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Projectile_StoneThrow_Kobold_Swarm
properties:
  Cost: Action
  'Damage: 1~4 + modifiers': 1d4 + Dexterity modifier Bludgeoning
  Details:
  - Ranged Unarmed Attack Roll
  - 'Range: 9 m (30 ft)'
---

# Throw Stone (Kobold)

> This article is about the version of the action used by kobolds. For other uses, see [Throw Stone (disambiguation)](../../disambiguation/throw-stone-disambiguation.md).

**Throw Stone** is a ranged ability used by Kobolds when they have been disarmed or deprived of their other abilities.

## Description

Throws a sharp stone at a foe.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Ranged Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 9 m (30 ft)

## Technical details

UID

`Projectile_StoneThrow_Kobold_Swarm`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), IsSwarmAttack

## How to learn

Used by creatures: [Kobold Scout](../../creatures/kobold-scout.md)

## Bugs

- This attack lacks the [IsHarmful](../../spells/technical/isharmful-spell-flag.md) spell flag and can therefore target creatures otherwise protected by [Sanctuary](../../spells/level-1/sanctuary.md).
