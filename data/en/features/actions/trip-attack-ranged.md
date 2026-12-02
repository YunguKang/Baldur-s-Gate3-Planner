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

> This article is about the ranged weapon action. For the melee version, see [Trip Attack (Melee)](https://bg3.wiki/wiki/Trip_Attack_(Melee)). For the passive feature that grants both weapon actions, see [Trip Attack](https://bg3.wiki/wiki/Trip_Attack).

**Trip Attack (Ranged)** is a [Battle Master](https://bg3.wiki/wiki/Battle_Master) fighter weapon action. This combat manoeuvre allows the Battle Master to deal damage to enemies with ranged weapons and possibly knock them prone.

## Description

A powerful shot that possibly knocks the target [Prone](https://bg3.wiki/wiki/Prone).

The target can't be Huge in size.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Superiority Die](https://bg3.wiki/wiki/Superiority_Die)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) (On Miss: Does not spend [Superiority Dice](https://bg3.wiki/wiki/Superiority_Die).)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) weapon)
  - Range: Normal weapon range

## Technical details

UID

`Projectile_TripAttack`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 3: [Battle Master](https://bg3.wiki/wiki/Battle_Master)

Granted by features:

- [Trip Attack](https://bg3.wiki/wiki/Trip_Attack)

## Notes

- The "Until long rest" duration of the prone inflicted by this weapon action does not mean that the target is permanently disabled. The affected target can still spend half of its movement to stand up at the start of its turn. However, if it is prevented from spending movement (e.g. by [Restrained](https://bg3.wiki/wiki/Restrained) or [Frightened](https://bg3.wiki/wiki/Frightened)), then the creature remains prone indefinitely.

## Bugs

- The in-game tooltip inaccurately states that the prone afflicted by this attack lasts for one turn.
- Despite the tooltip, this attack does not have a target size restriction.
