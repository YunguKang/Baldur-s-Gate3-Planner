---
id: slam-grym
title_en: Slam (Grym)
section: features/actions
source_url: https://bg3.wiki/wiki/Slam_(Grym)
source_revision: 423279
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_Slam_AdamantineGolem
properties:
  Cost: Action
  'Damage: 4~32 + modifiers': 4d8 + Strength modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - STR Save (Spell save DC)
  - 'Range: 3 m (10 ft)'
  - 'AoE: 1 m (3 ft) Radius'
---

# Slam (Grym)

> This article is about the version of the attack used by Grym. For other uses, see [Slam (disambiguation)](https://bg3.wiki/wiki/Slam_(disambiguation)).

**Slam** is a basic attack available to [Grym](../../creatures/grym.md). It is an unarmed attack that deals 4d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage and potentially knocks the target prone.

## Description

Hit a target and possibly knock it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~32 + modifiers**: 4d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 3 m (10 ft)
  - AoE: 1 m (3 ft) Radius

## At higher levels

On Tactician difficulty and above, Grym receives an unlisted +2d8 bonus to all damage it deals, increasing the damage of this attack to:

**Damage: 6~48 + modifiers**

6d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)

## Technical details

UID

`Target_Slam_AdamantineGolem`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Grym](../../creatures/grym.md)

## Notes

- **Slam** does an additional 2d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage on Tactician and Honour modes.
