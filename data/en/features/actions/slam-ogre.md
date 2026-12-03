---
id: slam-ogre
title_en: Slam (Ogre)
section: features/actions
source_url: https://bg3.wiki/wiki/Slam_(Ogre)
source_revision: 423282
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Actions that push or pull
uids:
- Target_Slam_Ogre
properties:
  Cost: Action
  'Damage: 2~16 + modifiers': 2d8 + Strength modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - DEX Save (Spell save DC)
  - 'Range: 3 m (10 ft)'
  - 'Pushes: 2 m (7 ft)'
---

# Slam (Ogre)

> This article is about the version of the attack used by Ogres. For other uses, see [Slam (disambiguation)](https://bg3.wiki/wiki/Slam_(disambiguation)).

**Slam** is a the basic attack available to [Ogres](../../races/ogre.md). It is an unarmed attack that deals 2d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage, pushes the target back 2 m (7 ft), and potentially knocks it prone.

## Description

Hit a target and possibly knock it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~16 + modifiers**: 2d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 3 m (10 ft)
  - Pushes: 2 m (7 ft)

## Technical details

UID

`Target_Slam_Ogre`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Ogres](https://bg3.wiki/wiki/Ogres)
