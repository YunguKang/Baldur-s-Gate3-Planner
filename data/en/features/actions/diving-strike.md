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

**Diving Strike** is a [Wildheart](../../classes/subclasses/wildheart.md) barbarian class action only available while using [Rage: Eagle Heart](rage-eagle-heart.md), allowing you to leap down on a target dealing damage and knocking them prone.

## Description

Leap down unto a foe below you, dealing normal weapon damage and knocking them [Prone](../../conditions/prone.md).

You do not take [falling damage](../../core-rules/falling-damage.md). You must be at least 1.5 m (5 ft) above your target.

Available only when [Raging](../../conditions/rage-condition.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: [Jump](jump.md) range
  - Targets: A creature at least 1.5 m (5 ft) below

## Technical details

UID

`Projectile_DivingStrike`

Spell flags

CombatLogSetSingleLineRoll, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 3: [Wildheart](../../classes/subclasses/wildheart.md)

Granted by spells:

- [Rage: Eagle Heart](rage-eagle-heart.md)

Used by creatures: [Shiv Dahlia](../../creatures/shiv-dahlia.md)

## Notes

- Any effects that boost jump range like the [Athlete](../../feats/feats.md) feat or [Enhance Leap](../../spells/level-1/enhance-leap.md) apply to Diving Strike as well. Refer to this [table of jump distance modifiers](jump.md) for an exhaustive list of such effects.
- This attack benefits from [high ground](../../core-rules/high-ground-rules.md) bonus to attack rolls. Note that this ability requires a 1.5 m (5 ft) elevation over the target, but the high ground bonus requires a slightly higher 2.5 m (8 ft) elevation.
- A stack of two [crates](../../disambiguation/crate.md) is sufficient to get the required 1.5 m (5 ft) height advantage against a target on level ground. It is also sufficient to unlock the +2 high ground bonus to the attack roll.
- Diving strike counts as a jump for the purposes of features like [Shockwave](../passive/shockwave.md).

## Bugs

- If this attack misses and [Reckless Attack](reckless-attack.md) is triggered in response, the attack roll is not actually rerolled, so it will always still miss. However, if Reckless Attack is already active, the attack roll is made with [Advantage](../../core-rules/advantage.md) as expected.
