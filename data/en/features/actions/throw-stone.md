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

> This article is about the generic version of the action used by many Act One enemies. For other uses, see [Throw Stone (disambiguation)](https://bg3.wiki/wiki/Throw_Stone_(disambiguation)).

**Throw Stone** is a ranged ability used by many enemies when they have been disarmed or deprived of their other abilities.

## Description

Throws a sharp stone at a foe.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~4 + modifiers**: 1d4 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - Ranged Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 9 m (30 ft)

## Technical details

UID

`Projectile_StoneThrow`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag))

## How to learn

Used by creatures: [Crusher](https://bg3.wiki/wiki/Crusher), [Bugbear Assassin](https://bg3.wiki/wiki/Bugbear_Assassin), [Entombed Warrior](https://bg3.wiki/wiki/Entombed_Warrior), [Fezzerk](https://bg3.wiki/wiki/Fezzerk), [Goblin Boss](https://bg3.wiki/wiki/Goblin_Boss), [Goblin Brawler](https://bg3.wiki/wiki/Goblin_Brawler), and [Goblin Warrior](https://bg3.wiki/wiki/Goblin_Warrior)

## Bugs

- This attack lacks the [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) spell flag and can therefore target creatures otherwise protected by [Sanctuary](https://bg3.wiki/wiki/Sanctuary).
