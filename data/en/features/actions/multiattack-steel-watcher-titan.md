---
id: multiattack-steel-watcher-titan
title_en: Multiattack (Steel Watcher Titan)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Steel_Watcher_Titan)
source_revision: 438019
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Slashing damage
uids:
- Target_SteelWatcher_Greatsword_Quadruped_Multiattack
properties:
  Cost: Action
  'Damage: 6~72 + modifiers': 3d12 + Strength modifier Slashing + 3d12 + Strength modifier Slashing
  Details:
  - Melee Weapon Attack Roll
  - 'Range: 3 m (10 ft)'
  - 'Targets: Prone, Restrained, or maimed creature'
  - Must be proficient with weapon
---

# Multiattack (Steel Watcher Titan)

> This article is about the Multiattack action used by the Steel Watcher Titan. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is a weapon action available to the [Steel Watcher Titan](../../creatures/steel-watcher-titan.md) that lets it strike twice with its [Watcher Greatsword](../../equipment/weapons/watcher-greatsword.md) on targets that are prone, restrained, or maimed.

## Description

Strike twice with a colossal blade to knock targets [Prone](../../conditions/prone.md) and [Maim](../../conditions/maimed.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~72 + modifiers**: 3d12 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 3d12 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: 3 m (10 ft)
  - Targets: [Prone](../../conditions/technical/prone-status-group.md), [Restrained](../../conditions/technical/restrained-status-group.md), or [maimed](https://bg3.wiki/wiki/Maimed_(condition)) creature
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_SteelWatcher_Greatsword_Quadruped_Multiattack`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## Condition: Maimed

**[Maimed](../../conditions/maimed.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- The affected creature's [Movement Speed](../../core-rules/resources.md) is reduced to 0.
- The affected creature has [Disadvantage](../../core-rules/advantage.md) on Dexterity [Saving Throws](../../core-rules/saving-throws.md).
- The condition is removed by healing.

## How to learn

Used by creatures: [Steel Watcher Titan](../../creatures/steel-watcher-titan.md)

## Notes

- The Steel Watcher Titan has [Launch Protocol: Bola](launch-protocol-bola.md) which can inflict the [Restrained](../../conditions/restrained.md) condition necessary for this multiattack. Its [Hellfire Watcher](../../creatures/hellfire-watcher.md) allies can also knock targets prone with their attacks to set up the Steel Watcher Titan's multiattack.
