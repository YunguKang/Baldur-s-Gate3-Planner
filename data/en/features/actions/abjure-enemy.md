---
id: abjure-enemy
title_en: Abjure Enemy
section: features/actions
source_url: https://bg3.wiki/wiki/Abjure_Enemy
source_revision: 437903
source_lastmod: '2026-11-28T13:23:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Channel Oath actions
uids:
- Target_AbjureEnemy
properties:
  Cost: Action + Channel Oath Charge
  Details:
  - 'WIS Save (On Save: Target is Slowed instead.)'
  - 'Range: 18 m (60 ft)'
---

# Abjure Enemy

**Abjure Enemy** is an [Oath of Vengeance](../../classes/subclasses/oath-of-vengeance.md) Paladin class action. This ability allows them to [Frighten](../../conditions/frightened.md) an enemy.

## Description

[Frighten](https://bg3.wiki/wiki/Abjure_Enemy:_Frightened) an enemy. They have [Disadvantage](../../core-rules/advantage.md) on [ability checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md), and they cannot move.

Fiends and undead have [Disadvantage](../../core-rules/advantage.md) on this [Saving Throw](../../core-rules/saving-throws.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Channel Oath Charge](../other/channel-oath-charge.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) (On Save: Target is [Slowed](https://bg3.wiki/wiki/Abjure_Enemy:_Slow) instead.)
  - Range: 18 m (60 ft)

## Technical details

UID

`Target_AbjureEnemy`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Abjure Enemy: Frightened

**[Abjure Enemy: Frightened](https://bg3.wiki/wiki/Abjure_Enemy:_Frightened)**

Duration: 3 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- The affected creature cannot move. Frightened creatures also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## Condition: Abjure Enemy: Slow

**[Abjure Enemy: Slow](https://bg3.wiki/wiki/Abjure_Enemy:_Slow)**

Duration: 3 turns

- The affected creature's [Movement speed](../../core-rules/resources.md) is halved. Taking damage ends this condition.

## How to learn

Classes:

- Class level 3: [Oath of Vengeance](../../classes/subclasses/oath-of-vengeance.md)
