---
id: repelling-protocol
title_en: Repelling Protocol
section: features/actions
source_url: https://bg3.wiki/wiki/Repelling_Protocol
source_revision: 337628
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Sources of Thunder damage
- Actions that push or pull
uids:
- Shout_SteelWatcher_Quadruped_Repel
properties:
  Cost: Bonus Action
  'Damage: 2~16': 2d8 Thunder
  Details:
  - 'STR Save (DC 18) (On Save: Targets still take damage but are not pushed back and knocked prone.)'
  - 'Range: Self'
  - 'AoE: 10 m (33 ft) Radius'
  - 'Pushes: 8 m (27 ft)'
---

# Repelling Protocol

**Repelling Protocol** is a bonus action available to the [Steel Watcher Titan](../../creatures/steel-watcher-titan.md) while in [Defensive Protocol: Bulwark](../../conditions/defensive-protocol-bulwark-condition.md) mode. It violently pushes away any creatures and knocks them prone.

## Description

Expel a wave of force to push assailants back 8 m (27 ft) and knock them [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~16**: 2d8 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18) (On Save: Targets still take damage but are not pushed back and knocked prone.)
  - Range: Self
  - AoE: 10 m (33 ft) Radius
  - Pushes: 8 m (27 ft)

## Technical details

UID

`Shout_SteelWatcher_Quadruped_Repel`

Spell flags

CannotRotate, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Granted by spells:

- [Defensive Protocol: Bulwark](defensive-protocol-bulwark.md)

Used by creatures: [Steel Watcher Titan](../../creatures/steel-watcher-titan.md)
