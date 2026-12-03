---
id: trip-attack-melee
title_en: Trip Attack (Melee)
section: features/actions
source_url: https://bg3.wiki/wiki/Trip_Attack_(Melee)
source_revision: 448890
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Strength saving throws
- Melee weapon attacks
- Actions
- Combat manoeuvres
- Bugs
uids:
- Target_TripAttack
properties:
  Cost: Action
  Cost on hit: Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - 'Melee Weapon Attack Roll (On Miss: Does not spend Superiority Dice.)'
  - STR Save
  - 'Range: Normal weapon range'
---

# Trip Attack (Melee)

> This article is about the melee weapon action. For the ranged version, see [Trip Attack (Ranged)](trip-attack-ranged.md). For the passive feature that grants both weapon actions, see [Trip Attack](../passive/trip-attack.md).

**Trip Attack (Melee)** is a [Battle Master](../../classes/subclasses/battle-master.md) fighter weapon action. This combat manoeuvre allows the Battle Master to deal damage to enemies with melee weapons and possibly knock them prone.

## Description

A powerful attack that possibly knocks the target [Prone](../../conditions/prone.md).

The target can't be Huge in size.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Superiority Die](../other/superiority-die.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md) (On Miss: Does not spend [Superiority Dice](../other/superiority-die.md).)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md)
  - Range: Normal weapon range

## At higher levels

At level 10 with [Improved Combat Superiority](../passive/improved-combat-superiority.md) the damage bonus increases from 1d8 to 1d10.

## Technical details

UID

`Target_TripAttack`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Trip Attack](../passive/trip-attack.md)

## Bugs

- Despite the tooltip, this attack does not have a target size restriction.
