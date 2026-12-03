---
id: merciless-crush
title_en: Merciless Crush
section: features/actions
source_url: https://bg3.wiki/wiki/Merciless_Crush
source_revision: 292540
source_lastmod: '2026-11-28T13:28:00Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Slashing damage
uids:
- Target_Crush_DarkVine_Giant
properties:
  Cost: Action
  'Damage: 4~24': 4d6 Slashing
  Details:
  - 'DEX Save (DC 16) (On Save: Targets still take half damage.)'
  - 'Range: 6 m (20 ft)'
  - 'AoE: 2 m (7 ft) Radius'
---

# Merciless Crush

**Merciless Crush** is a [class action](../../core-rules/actions.md) used by [Giant Shadow Creepers](../../creatures/giant-shadow-creeper.md). It can hit multiple nearby enemies with slashing damage and potentially knock them down.

## Description

Crush a foe and make them [Prone](../../conditions/prone.md), unless they make a successful Dexterity save, which also halves the damage.

On a successful save, the target still takes half damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24**: 4d6 [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16) (On Save: Targets still take half damage.)
  - Range: 6 m (20 ft)
  - AoE: 2 m (7 ft) Radius

## Technical details

UID

`Target_Crush_DarkVine_Giant`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Giant Shadow Creeper](../../creatures/giant-shadow-creeper.md)
