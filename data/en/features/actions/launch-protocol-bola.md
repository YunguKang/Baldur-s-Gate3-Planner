---
id: launch-protocol-bola
title_en: 'Launch Protocol: Bola'
section: features/actions
source_url: https://bg3.wiki/wiki/Launch_Protocol:_Bola
source_revision: 379133
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Ranged spell attacks
- Bonus actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Projectile_SteelWatcher_Quadruped_Bola
properties:
  Cost: Bonus Action
  'Damage: 2~24': 2d12 Bludgeoning
  Details:
  - Ranged Spell Attack Roll
  - DEX Save (DC 16)
  - 'Range: 18 m (60 ft)'
---

# Launch Protocol: Bola

**Launch Protocol: Bola** is a bonus action used by the [Steel Watcher Titan](../../creatures/steel-watcher-titan.md) which allows it to shoot a [Restraining](../../conditions/restrained.md) projectile at a distant target. It cannot be used while in [Defensive Protocol: Bulwark](../../conditions/defensive-protocol-bulwark-condition.md) mode.

## Description

Shoot a projectile that possibly [Restrains](../../conditions/restrained.md) your target.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~24**: 2d12 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Ranged Spell [Attack Roll](../../core-rules/attacks.md)
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)
  - Range: 18 m (60 ft)

## Technical details

UID

`Projectile_SteelWatcher_Quadruped_Bola`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Restrained

**[Restrained](../../conditions/restrained.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- Cannot move. [Attack Rolls](../../core-rules/attacks.md) against the affected entity have [Advantage](../../core-rules/advantage.md), while the entity's [Attack Rolls](../../core-rules/attacks.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md)

## How to learn

Used by creatures: [Steel Watcher Titan](../../creatures/steel-watcher-titan.md)

## Bugs

- The in-game tooltip claims this attack uses a Strength save but actually uses a Dexterity save.
