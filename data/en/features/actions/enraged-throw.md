---
id: enraged-throw
title_en: Enraged Throw
section: features/actions
source_url: https://bg3.wiki/wiki/Enraged_Throw
source_revision: 391871
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Throw_FrenziedThrow
properties:
  Cost: Bonus Action
  Damage: Normal weapon damage
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
---

# Enraged Throw

**Enraged Throw** is a [Berserker](../../classes/subclasses/berserker.md) [barbarian](../../classes/barbarian.md) bonus action. This ability allows the Berserker to make a ranged attack using nearby items or creatures.

## Description

Pick up an item or creature and throw it at a target, dealing additional damage and knocking it [Prone](../../conditions/prone.md).

Your [Strength](../../core-rules/abilities/strength.md) affects the additional damage and how much weight you can throw. Heavier items deal more damage.

The damage of weapons with the [Thrown](../../equipment/weapon-properties/thrown.md) property is the same as the weapon's melee damage.

You also deal additional damage based on your [Strength](../../core-rules/abilities/strength.md).

Available only when [Frenzied](../../conditions/frenzied.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)

AoE: 1.5 m (5 ft) Radius (To pick up objects or creatures)

## Technical details

UID

`Throw_FrenziedThrow`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), CombatLogSetSingleLineRoll, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), InventorySelection, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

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

- Class level 3: [Berserker](../../classes/subclasses/berserker.md)

Used by creatures: [Abby](../../creatures/abby.md), [Bombasto](../../creatures/bombasto.md), [Gleeful Clong](../../creatures/gleeful-clong.md), [Inku Neza](../../creatures/inku-neza.md), and [Lord Jannath's Bodyguard](../../creatures/lord-jannaths-bodyguard.md)

## Notes

- There is no saving throw to avoid the [Prone](../../conditions/prone.md) effect from this attack.
- This ability synergizes well with [sources of additional bonus actions](../../lists/list-of-sources-of-additional-resources.md).
- Unless otherwise noted, the notes from [Throw](throw.md) apply to enraged throw as well.

## Bugs

- Unlike with an ordinary [Throw](throw.md), throwing [Boo](../../creatures/boo.md) with enraged throw will not [Blind](../../conditions/blinded.md) the target.
