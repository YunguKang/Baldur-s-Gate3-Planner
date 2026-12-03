---
id: throw-stone
title_en: Throw Stone
section: features/actions
source_url: https://bg3.wiki/wiki/Throw_Stone
source_revision: 424205
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Projectile_StoneThrow
properties:
  Cost: Action
  'Damage: 1~4 + modifiers': 1d4 + Strength modifier Bludgeoning
  Details:
  - Ranged Unarmed Attack Roll
  - 'Range: 9 m (30 ft)'
---

# Throw Stone

> This article is about the generic version of the action used by many Act One enemies. For other uses, see [Throw Stone (disambiguation)](../../disambiguation/throw-stone-disambiguation.md).

**Throw Stone** is a ranged ability used by many enemies when they have been disarmed or deprived of their other abilities.

## Description

Throws a sharp stone at a foe.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Ranged Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 9 m (30 ft)

## Technical details

UID

`Projectile_StoneThrow`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## How to learn

Used by creatures: [Crusher](../../creatures/crusher.md), [Bugbear Assassin](../../creatures/bugbear-assassin.md), [Entombed Warrior](../../creatures/entombed-warrior.md), [Fezzerk](../../creatures/fezzerk.md), [Goblin Boss](../../creatures/goblin-boss.md), [Goblin Brawler](../../creatures/goblin-brawler.md), and [Goblin Warrior](../../creatures/goblin-warrior.md)

## Bugs

- This attack lacks the [IsHarmful](../../spells/technical/isharmful-spell-flag.md) spell flag and can therefore target creatures otherwise protected by [Sanctuary](../../spells/level-1/sanctuary.md).
