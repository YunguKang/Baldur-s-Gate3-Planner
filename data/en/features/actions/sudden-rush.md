---
id: sudden-rush
title_en: Sudden Rush
section: features/actions
source_url: https://bg3.wiki/wiki/Sudden_Rush
source_revision: 366494
source_lastmod: '2026-11-28T13:28:13Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
uids:
- Shout_SuddenRush_Gnoll
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Duration: 1 turn'
---

# Sudden Rush

**Sudden Rush** is a class action available to [Gnolls](../../races/gnoll.md). It combines the effects of a normal [Dash](dash.md) and [Disengage](disengage.md).

## Description

Increase your [movement speed](../../core-rules/resources.md) to 18 m (60 ft). Moving no longer provokes Opportunity Attacks.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Duration: 1 turn

## Technical details

UID

`Shout_SuddenRush_Gnoll`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Sudden Rush

**[Sudden Rush](../../conditions/sudden-rush-condition.md)**

Duration: 1 turn

- [Movement speed](../../core-rules/resources.md) is increased to 18 m (60 ft) and moving doesn't provoke [Opportunity Attacks](../passive/opportunity-attack.md).

## How to learn

Used by creatures: [Gnoll](../../races/gnoll.md) and [Newborn Gnoll](../../creatures/newborn-gnoll.md)

## Bugs

- The in-game tooltip states that it increases movement speed *by* 18 m (60 ft), but the actual increase is 9 m (30 ft) which is the same as a normal [Dash](dash.md).
