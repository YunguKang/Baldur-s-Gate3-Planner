---
id: trip-attack-ranged
title_en: Trip Attack (Ranged)
section: features/actions
source_url: https://bg3.wiki/wiki/Trip_Attack_(Ranged)
source_revision: 444229
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Strength saving throws
- Ranged weapon attacks
- Actions
- Combat manoeuvres
- Bugs
uids:
- Projectile_TripAttack
properties:
  Cost: Action
  Cost on hit: Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - 'Ranged Weapon Attack Roll (On Miss: Does not spend Superiority Dice.)'
  - STR Save (DC weapon)
  - 'Range: Normal weapon range'
---

# Trip Attack (Ranged)

> This article is about the ranged weapon action. For the melee version, see [Trip Attack (Melee)](trip-attack-melee.md). For the passive feature that grants both weapon actions, see [Trip Attack](../passive/trip-attack.md).

**Trip Attack (Ranged)** is a [Battle Master](../../classes/subclasses/battle-master.md) fighter weapon action. This combat manoeuvre allows the Battle Master to deal damage to enemies with ranged weapons and possibly knock them prone.

## Description

A powerful shot that possibly knocks the target [Prone](../../conditions/prone.md).

The target can't be Huge in size.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Superiority Die](../other/superiority-die.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md) (On Miss: Does not spend [Superiority Dice](../other/superiority-die.md).)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) weapon)
  - Range: Normal weapon range

## Technical details

UID

`Projectile_TripAttack`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: Until [long rest](../../core-rules/resting.md)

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

## Notes

- The "Until long rest" duration of the prone inflicted by this weapon action does not mean that the target is permanently disabled. The affected target can still spend half of its movement to stand up at the start of its turn. However, if it is prevented from spending movement (e.g. by [Restrained](../../conditions/restrained.md) or [Frightened](../../conditions/frightened.md)), then the creature remains prone indefinitely.

## Bugs

- The in-game tooltip inaccurately states that the prone afflicted by this attack lasts for one turn.
- Despite the tooltip, this attack does not have a target size restriction.
