---
id: slam-ansur
title_en: Slam (Ansur)
section: features/actions
source_url: https://bg3.wiki/wiki/Slam_(Ansur)
source_revision: 423272
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_Slam_Dragon_Skeletal
properties:
  Cost: Action
  'Damage: 6~48 + modifiers': 6d8 + Strength modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - 'Range: 4 m (13 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Recharge: Per turn'
---

# Slam (Ansur)

> This article is about the version of the attack used by Ansur. For other uses, see [Slam (disambiguation)](https://bg3.wiki/wiki/Slam_(disambiguation)).

**Slam** is a class action available to [Ansur](../../creatures/ansur.md) that deals melee bludgeoning damage.

## Description

Slam the ground, possibly knocking nearby targets [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~48 + modifiers**: 6d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 4 m (13 ft)
  - AoE: 3 m (10 ft) Radius
  - Recharge: Per turn

## Technical details

UID

`Target_Slam_Dragon_Skeletal`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Ansur](../../creatures/ansur.md)

## Notes

- Despite its description, this attack always knocks targets Prone.
