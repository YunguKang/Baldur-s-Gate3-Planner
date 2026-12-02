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

> This article is about the melee weapon action. For the ranged version, see [Trip Attack (Ranged)](https://bg3.wiki/wiki/Trip_Attack_(Ranged)). For the passive feature that grants both weapon actions, see [Trip Attack](https://bg3.wiki/wiki/Trip_Attack).

**Trip Attack (Melee)** is a [Battle Master](https://bg3.wiki/wiki/Battle_Master) fighter weapon action. This combat manoeuvre allows the Battle Master to deal damage to enemies with melee weapons and possibly knock them prone.

## Description

A powerful attack that possibly knocks the target [Prone](https://bg3.wiki/wiki/Prone).

The target can't be Huge in size.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Superiority Die](https://bg3.wiki/wiki/Superiority_Die)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) (On Miss: Does not spend [Superiority Dice](https://bg3.wiki/wiki/Superiority_Die).)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: Normal weapon range

## At higher levels

At level 10 with [Improved Combat Superiority](https://bg3.wiki/wiki/Improved_Combat_Superiority) the damage bonus increases from 1d8 to 1d10.

## Technical details

UID

`Target_TripAttack`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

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

## Bugs

- Despite the tooltip, this attack does not have a target size restriction.
