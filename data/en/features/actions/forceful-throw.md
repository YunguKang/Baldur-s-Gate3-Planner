---
id: forceful-throw
title_en: Forceful Throw
section: features/actions
source_url: https://bg3.wiki/wiki/Forceful_Throw
source_revision: 355926
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Bludgeoning damage
uids:
- Throw_LOW_Poltergeist_Telekinesis
- Throw_LOW_Poltergeist_Telekinesis_Combat
properties:
  Cost: Action
  'Damage: 1~10': 1d10 Bludgeoning
  Details:
  - DEX Save (DC 15)
  - 'Range: 18 m (60 ft)'
  - 'AoE: 1 m (3 ft) Radius'
---

# Forceful Throw

**Forceful Throw** is a class action used by [Poltergeists](../../creatures/poltergeist.md) to throw objects at the players.

## Description

Throw an item at a creature, wounding it and possibly knocking it [Prone](../../conditions/prone.md).

Heavier items deal more damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~10**: 1d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)
  - Range: 18 m (60 ft)
  - AoE: 1 m (3 ft) Radius

## Technical details

UIDs

`Throw_LOW_Poltergeist_Telekinesis`

`Throw_LOW_Poltergeist_Telekinesis_Combat`

Spell flags

AbortOnSecondarySpellRollFail, [AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), CombatLogSetSingleLineRoll, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), InventorySelection, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Poltergeist](../../creatures/poltergeist.md)

## Notes

- The damage goes up to 2d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) for medium size objects and 3d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) for heavier objects.
- This action is explicitly coded to exclude [Oskar Fevras](../../creatures/oskar-fevras.md) and [Lady Jannath](../../creatures/fireliia-jannath.md) as valid targets.
