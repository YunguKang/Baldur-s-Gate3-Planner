---
id: diving-strike
title_en: Diving Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Diving_Strike
source_revision: 432442
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Bugs
uids:
- Projectile_DivingStrike
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Jump range'
  - 'Targets: A creature at least 1.5 m (5 ft) below'
---

# Diving Strike

**Diving Strike** is a [Wildheart](https://bg3.wiki/wiki/Wildheart) barbarian class action only available while using [Rage: Eagle Heart](https://bg3.wiki/wiki/Rage:_Eagle_Heart), allowing you to leap down on a target dealing damage and knocking them prone.

## Description

Leap down unto a foe below you, dealing normal weapon damage and knocking them [Prone](https://bg3.wiki/wiki/Prone).

You do not take [falling damage](https://bg3.wiki/wiki/Falling_damage). You must be at least 1.5 m (5 ft) above your target.

Available only when [Raging](https://bg3.wiki/wiki/Rage_(condition)).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: [Jump](https://bg3.wiki/wiki/Jump) range
  - Targets: A creature at least 1.5 m (5 ft) below

## Technical details

UID

`Projectile_DivingStrike`

Spell flags

CombatLogSetSingleLineRoll, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsJump](https://bg3.wiki/wiki/IsJump_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 3: [Wildheart](https://bg3.wiki/wiki/Wildheart)

Granted by spells:

- [Rage: Eagle Heart](https://bg3.wiki/wiki/Rage:_Eagle_Heart)

Used by creatures: [Shiv Dahlia](https://bg3.wiki/wiki/Shiv_Dahlia)

## Notes

- Any effects that boost jump range like the [Athlete](https://bg3.wiki/wiki/Athlete) feat or [Enhance Leap](https://bg3.wiki/wiki/Enhance_Leap) apply to Diving Strike as well. Refer to this [table of jump distance modifiers](https://bg3.wiki/wiki/Jump#Notes) for an exhaustive list of such effects.
- This attack benefits from [high ground](https://bg3.wiki/wiki/High_ground_rules) bonus to attack rolls. Note that this ability requires a 1.5 m (5 ft) elevation over the target, but the high ground bonus requires a slightly higher 2.5 m (8 ft) elevation.
- A stack of two [crates](https://bg3.wiki/wiki/Crate) is sufficient to get the required 1.5 m (5 ft) height advantage against a target on level ground. It is also sufficient to unlock the +2 high ground bonus to the attack roll.
- Diving strike counts as a jump for the purposes of features like [Shockwave](https://bg3.wiki/wiki/Shockwave).

## Bugs

- If this attack misses and [Reckless Attack](https://bg3.wiki/wiki/Reckless_Attack) is triggered in response, the attack roll is not actually rerolled, so it will always still miss. However, if Reckless Attack is already active, the attack roll is made with [Advantage](https://bg3.wiki/wiki/Advantage) as expected.
