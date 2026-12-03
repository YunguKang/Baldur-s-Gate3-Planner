---
id: pounce-panther
title_en: Pounce (Panther)
section: features/actions
source_url: https://bg3.wiki/wiki/Pounce_(Panther)
source_revision: 449273
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions
- Movement-expending actions
- Sources of Piercing damage
- Bugs
uids:
- Projectile_Pounce_Panther_Summon
properties:
  Cost: Action + Movement Speed
  'Damage: 2~16 + modifiers': 2d8 + Dexterity modifier Piercing
  Details:
  - STR Save (Spell save DC)
  - 'Range: Jump range'
  - 'Recharge: Per turn'
---

# Pounce (Panther)

> This article is about the panther attack. For other uses, see [Pounce (disambiguation)](https://bg3.wiki/wiki/Pounce_(disambiguation)).

**Pounce** is an action available in [Wild Shape: Panther](wild-shape-panther.md) form. It can be used to knock a target [Prone](../../conditions/prone.md), making it susceptible to [Jugular Strike](jugular-strike.md).

## Description

Leap at a target to bite it and potentially knock it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Movement Speed](../../core-rules/resources.md)
- **Damage: 2~16 + modifiers**: 2d8 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: [Jump](jump.md) range
  - Recharge: Per turn

## At higher levels

- At level 4, this attack deals an additional 1d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.
- At level 8, this additional damage becomes 1d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).
- At level 12, this additional damage becomes 1d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).

## Technical details

UID

`Projectile_Pounce_Panther_Summon`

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

Used by creatures: [Wild Shape: Panther](wild-shape-panther.md)

## Notes

- The range is equal to the normal [Jump](jump.md) range which with the panther's [Strength](../../core-rules/abilities/strength.md) of 14 is 6.5 m (22 ft). Any modifiers that affect jump range also apply to Pounce.
- Unlike a normal jump, the movement cost of Pounce is equal to the distance travelled. With jump range bonuses like [Enhance Leap](../../spells/level-1/enhance-leap.md), the range of Pounce will be limited by your movement speed.
- Also, unlike similar wild shape pounce abilities such as [Pounce (Dilophosaurus)](pounce-dilophosaurus.md) or [Crushing Flight](crushing-flight-owlbear-wild-shape.md), the panther's pounce requires a full [Action](../../core-rules/resources.md).
- Pounce does not count as an attack for the purposes of [Wild Strike](../passive/wild-strike.md) and [Improved Wild Strike](../passive/improved-wild-strike.md) so you cannot pounce and attack with the same [Action](../../core-rules/resources.md).

## Bugs

- The in-game tooltip says the damage dealt is [Piercing](../../core-rules/damage-types/piercing.md), but it actually is [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).
