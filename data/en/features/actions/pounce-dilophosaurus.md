---
id: pounce-dilophosaurus
title_en: Pounce (Dilophosaurus)
section: features/actions
source_url: https://bg3.wiki/wiki/Pounce_(Dilophosaurus)
source_revision: 444658
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Movement-expending actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Projectile_Pounce_Dilophosaurus
properties:
  Cost: Bonus Action + Movement Speed
  'Damage: 2~12 + modifiers': 2d6 + Strength modifier Bludgeoning
  Details:
  - STR Save (Spell save DC)
  - 'Range: Jump range'
---

# Pounce (Dilophosaurus)

> This article is about the Dilophosaurus action. For other uses, see [Pounce (disambiguation)](https://bg3.wiki/wiki/Pounce_(disambiguation)).

**Pounce** is a bonus action available in [Wild Shape: Dilophosaurus](wild-shape-dilophosaurus.md) form. It is a leaping attack that can knock targets [Prone](../../conditions/prone.md).

## Description

Leap at a target to bite it and potentially knock it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Movement Speed](../../core-rules/resources.md)
- **Damage: 2~12 + modifiers**: 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: [Jump](jump.md) range

## At higher levels

- At level 4, this attack deals an additional 1d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.
- At level 8, this additional damage becomes 1d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).
- At level 12, this additional damage becomes 1d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).

## Technical details

UID

`Projectile_Pounce_Dilophosaurus`

Spell flags

[IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md)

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

Used by creatures: [Wild Shape: Dilophosaurus](wild-shape-dilophosaurus.md)

## Notes

- The range is equal to a normal [Jump](jump.md) range which with the dilophosaurus' [Strength](../../core-rules/abilities/strength.md) of 19 is 8.5 m (28 ft). Any modifiers that affect jump range also apply to Pounce.
- Unlike a normal jump, the movement cost of Pounce is equal to the distance travelled. With jump range bonuses like [Enhance Leap](../../spells/level-1/enhance-leap.md), the range of Pounce will be limited by your movement speed.
- Also unlike a normal jump, this action must explicitly target a creature rather than a point on the ground.

## Bugs

- The in-game tooltip says the damage dealt is [Piercing](../../core-rules/damage-types/piercing.md), but it actually is [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).
