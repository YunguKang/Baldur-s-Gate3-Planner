---
id: burrow-badger
title_en: Burrow (Badger)
section: features/actions
source_url: https://bg3.wiki/wiki/Burrow_(Badger)
source_revision: 416845
source_lastmod: '2026-11-28T13:21:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Movement-expending actions
- Teleportation actions
uids:
- Target_Burrow_GiantBadger
properties:
  Cost: Action + 6 m (20 ft) Movement Speed
  Details:
  - DEX Save (DC 13)
  - 'Range: 12 m (40 ft)'
  - 'AoE: 3 m (10 ft) Radius'
---

# Burrow (Badger)

> This article is about the version of the ability available to Giant Badgers. For other uses, see [Burrow (disambiguation)](https://bg3.wiki/wiki/Burrow_(disambiguation)).

**Burrow** is a [Wild Shape: Badger](wild-shape-badger.md) action. Badgers use this ability to burrow themselves underground and traverse through terrain.

## Description

Burrow into the ground and emerge at the target position, possibly knocking nearby creatures [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 6 m (20 ft) [Movement Speed](../../core-rules/resources.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)
  - Range: 12 m (40 ft)
  - AoE: 3 m (10 ft) Radius

## Technical details

UID

`Target_Burrow_GiantBadger`

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Wild Shape: Badger](wild-shape-badger.md)

## Notes

- Unlike most Wild Shape actions, this attack has a fixed DC of 13 which does not scale with the druid's spellcasting modifier.
