---
id: deadly-leap
title_en: Deadly Leap
section: features/actions
source_url: https://bg3.wiki/wiki/Deadly_Leap
source_revision: 440464
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Movement-expending actions
- Sources of Bludgeoning damage
- Sources of Slashing damage
- Actions that push or pull
uids:
- Projectile_Jump_Bulette
- Projectile_Jump_Bulette_Spawn
properties:
  Cost: 6 m (20 ft) Movement Speed
  'Damage: 14~44': 3d6 + 4 Bludgeoning + 3d6 + 4 Slashing
  Details:
  - 'STR Save (DC 16) (On Save: Targets are still pushed back and take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Pushes: 4 m (13 ft) (halved on successful save)'
  - 'Recharge: Per turn'
---

# Deadly Leap

**Deadly Leap** is a class action used by the Bulette. The Bulette leaps into the air and creates a blast on landing, dealing damage both with the force of the jump and its sharp claws.

## Description

Leap to your targets, pushing them back 4 m (13 ft), and possibly making them fall [Prone](../../conditions/prone.md)

## Properties

- **Cost**: 6 m (20 ft) [Movement Speed](../../core-rules/resources.md)
- **Damage: 14~44**: 3d6 + 4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 3d6 + 4 [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16) (On Save: Targets are still pushed back and take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 4 m (13 ft) Radius
  - Pushes: 4 m (13 ft) (halved on successful save)
  - Recharge: Per turn

## Technical details

UIDs

`Projectile_Jump_Bulette`

Jump action

`Projectile_Jump_Bulette_Spawn`

Explosion triggered by the jump that applies the damage and prone effect

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Bulette (creature)](../../creatures/bulette-creature.md)
