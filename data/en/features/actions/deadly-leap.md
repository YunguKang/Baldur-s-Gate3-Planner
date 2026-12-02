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

Leap to your targets, pushing them back 4 m (13 ft), and possibly making them fall [Prone](https://bg3.wiki/wiki/Prone)

## Properties

- **Cost**: 6 m (20 ft) [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed)
- **Damage: 14~44**: 3d6 + 4 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 3d6 + 4 [Slashing](https://bg3.wiki/wiki/Slashing)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 16) (On Save: Targets are still pushed back and take half damage.)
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

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), [IsJump](https://bg3.wiki/wiki/IsJump_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Bulette (creature)](https://bg3.wiki/wiki/Bulette_(creature))
