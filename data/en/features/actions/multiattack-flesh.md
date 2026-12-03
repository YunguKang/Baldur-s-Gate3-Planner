---
id: multiattack-flesh
title_en: Multiattack (Flesh)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Flesh)
source_revision: 449132
source_lastmod: '2026-11-28T13:25:29Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_Multiattack_FleshGolem
- Target_Multiattack_FleshGolem_EasyMode
properties:
  Cost: Action
  'Damage: 8~64 + modifiers': 4d8 + Strength modifier Bludgeoning + 4d8 + Strength modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - STR Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Multiattack (Flesh)

> This article is about the Multiattack action used by Flesh. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an action available to [Flesh](../../creatures/flesh.md) that allows him to make two rapid fist strikes after going [Berserk](../passive/berserk.md). He can also use this attack against [Paralysed](../../conditions/paralysed.md) targets without being berserk.

## Description

Aim multiple attacks at a target. If you have gone [Berserk](../../conditions/berserk-condition.md), the target is also knocked [Prone](../../conditions/prone.md).

The target must be [Paralysed](../../conditions/paralysed.md), or the flesh golem must be Berserk.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 8~64 + modifiers**: 4d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 4d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

In [Explorer](../../core-rules/difficulty.md) difficulty, the damage is reduced to

Damage: 4~24 + modifiers2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)

## Technical details

UIDs

`Target_Multiattack_FleshGolem`

Balanced difficulty version

`Target_Multiattack_FleshGolem_EasyMode`

Explorer version with reduced damage

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Flesh](../../creatures/flesh.md)
