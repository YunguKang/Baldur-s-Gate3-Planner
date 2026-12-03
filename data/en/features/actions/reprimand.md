---
id: reprimand
title_en: Reprimand
section: features/actions
source_url: https://bg3.wiki/wiki/Reprimand
source_revision: 446587
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_SteelWatcher_Biped_Pacify
properties:
  Cost: Action
  'Damage: 3~24 + modifiers': 3d8 + Strength modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - STR Save (DC 16)
  - 'Melee: 1.5 m (5 ft)'
---

# Reprimand

**Reprimand** is an unarmed melee attack used by [Steel Watchers](../../creatures/steel-watcher-creature.md) and [Hellfire Watchers](https://bg3.wiki/wiki/Hellfire_Watchers) if they are disarmed.

## Description

A pacifying strike that knocks the target [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~24 + modifiers**: 3d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_SteelWatcher_Biped_Pacify`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Steel Watcher (creature)](../../creatures/steel-watcher-creature.md) and [Hellfire Watcher](../../creatures/hellfire-watcher.md)
