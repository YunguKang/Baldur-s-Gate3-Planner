---
id: telekinetic-thrust
title_en: Telekinetic Thrust
section: features/actions
source_url: https://bg3.wiki/wiki/Telekinetic_Thrust
source_revision: 335619
source_lastmod: '2026-11-28T13:27:20Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions
- Sources of Force damage
- Actions that push or pull
uids:
- Target_LOW_Poltergeist_Shove
properties:
  Cost: Action
  'Damage: 7~34': 3d10 + 4 Force
  Details:
  - 'STR Save (DC 15) (On Save: Target still takes half damage but isn''t shoved or prone.)'
  - 'Range: 9 m (30 ft)'
  - 'Pushes: 4 m (13 ft)'
---

# Telekinetic Thrust

**Telekinetic Thrust** is an action available to [Poltergeists](../../creatures/poltergeist.md) that allows them to use telekinesis to shove targets, dealing [Force](../../core-rules/damage-types/force.md) damage.

## Description

Shove a target with your mind.

The shove distance depends on your [Strength](../../core-rules/abilities/strength.md) and the target's weight.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 7~34**: 3d10 + 4 [Force](../../core-rules/damage-types/force.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15) (On Save: Target still takes half damage but isn't shoved or prone.)
  - Range: 9 m (30 ft)
  - Pushes: 4 m (13 ft)

## Technical details

UID

`Target_LOW_Poltergeist_Shove`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Poltergeist](../../creatures/poltergeist.md)
