---
id: shadowjaw-bite
title_en: Shadowjaw Bite
section: features/actions
source_url: https://bg3.wiki/wiki/Shadowjaw_Bite
source_revision: 315124
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Sources of Piercing damage
uids:
- Target_Bite_ShadowMastiff
properties:
  Cost: Action
  'Damage: 2~12 + modifiers': 2d6 + Strength modifier Piercing
  Details:
  - Melee Unarmed Attack Roll
  - STR Save (DC 13)
  - 'Melee: 1.5 m (5 ft)'
---

# Shadowjaw Bite

**Shadowjaw Bite** is the basic attack available to [Shadow Mastiffs](https://bg3.wiki/wiki/Shadow_Mastiff). It deals 2d6 [Piercing](../../core-rules/damage-types/piercing.md) damage and possibly knocks the target prone.

## Description

Sink your teeth into a target and possibly knock it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12 + modifiers**: 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Bite_ShadowMastiff`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Doggy](../../creatures/doggy.md), [Shadow Mastiff](https://bg3.wiki/wiki/Shadow_Mastiff), and [Shadow Mastiff Alpha](../../creatures/shadow-mastiff-alpha.md)
