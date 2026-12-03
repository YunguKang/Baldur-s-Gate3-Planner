---
id: fist-of-unbroken-air
title_en: Fist of Unbroken Air
section: features/actions
source_url: https://bg3.wiki/wiki/Fist_of_Unbroken_Air
source_revision: 418553
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions
- Ki actions
- Sources of Bludgeoning damage
- Actions that push or pull
uids:
- Target_FistOfUnbrokenAir
properties:
  Cost: Action + 2 Ki Points
  'Damage: 3~30': 3d10 Bludgeoning
  Details:
  - 'STR Save (Spell save DC) (On Save: Target still takes half damage but suffers no other effect.)'
  - 'Range: 9 m (30 ft)'
  - 'Pushes: 6 m (20 ft)'
---

# Fist of Unbroken Air

**Fist of Unbroken Air** is an action that allows a [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) monk to punch an enemy at distance, sending them flying backwards.

## Description

Push the target back 6 m (20 ft) and knock it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 2 [Ki Points](../other/ki-point.md)
- **Damage: 3~30**: 3d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target still takes half damage but suffers no other effect.)
  - Range: 9 m (30 ft)
  - Pushes: 6 m (20 ft)

## At higher levels

At level 9 with [Improved Elemental Casting](../passive/improved-elemental-casting.md), the damage increases to 4d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).

## Technical details

UID

`Target_FistOfUnbrokenAir`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Grants:

- [Martial Arts: Bonus Unarmed Strike](../passive/martial-arts-bonus-unarmed-strike.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 3: [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md)
