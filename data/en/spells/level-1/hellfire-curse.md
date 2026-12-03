---
id: hellfire-curse
title_en: Hellfire Curse
section: spells/level-1
source_url: https://bg3.wiki/wiki/Hellfire_Curse
source_revision: 279070
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Wisdom saving throws
- Bonus actions
uids:
- Target_SteelWatcher_Quadruped_ScryingForWeaknesses
properties:
  Cost: Bonus Action
  Details:
  - WIS Save (DC 16)
  - 'Range: 9 m (30 ft)'
  - 'AoE: 6 m (20 ft) Radius'
---

# Hellfire Curse

**Hellfire Curse** is a [level 1 spell](../spells.md). It is used by the [Steel Watcher Titan](../../creatures/steel-watcher-titan.md). This ability allows the Steel Watcher to curse up to 3 targets, making them more susceptible to its crowd control. It cannot be learned by party members.

## Description

Induce a spark of hellfire within a target to give them [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md), [Dexterity](../../core-rules/abilities/dexterity.md), and [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md)

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)
  - Range: 9 m (30 ft)
  - AoE: 6 m (20 ft) Radius

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_SteelWatcher_Quadruped_ScryingForWeaknesses`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Hellfire Curse

**[Hellfire Curse](../../conditions/hellfire-curse-condition.md)**

Duration: 3 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- Hellfire roiling within this creature gives it [Disadvantage](../../core-rules/advantage.md) on Strength, Dexterity, and Constitution [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Used by creatures: [Steel Watcher Titan](../../creatures/steel-watcher-titan.md)

## Notes

- As this is a spell it is affected by [Counterspell](../level-3/counterspell.md) and cannot be used while [Silenced](../../conditions/silenced.md).
