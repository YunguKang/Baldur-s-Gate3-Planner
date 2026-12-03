---
id: commanders-strike
title_en: Commander's Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Commander's_Strike
source_revision: 444245
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bonus actions
- Combat manoeuvres
uids:
- Target_CommandersStrike
- Target_MAG_CommanderStrike
properties:
  Cost: Action + Bonus Action + Superiority Die
  Details: 'Range: 9 m (30 ft)'
---

# Commander's Strike

**Commander's Strike** is a [Battle Master](../../classes/subclasses/battle-master.md) fighter class action. This combat manoeuvre allows the fighter to expend an action, bonus action, and Superiority Dice to have an ally make a single melee weapon attack as a reaction on one of their subsequent turns.

## Description

Direct an ally to strike a foe. The ally uses a reaction on their next turn to make a [weapon attack](commanders-strike-attack.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Bonus Action](../../core-rules/resources.md) + [Superiority Die](../other/superiority-die.md)
- **Details**: Range: 9 m (30 ft)

## Technical details

UIDs

`Target_CommandersStrike`

The standard version

`Target_MAG_CommanderStrike`

The version granted by equipment

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Grants:

- [Commander's Strike (Attack)](commanders-strike-attack.md)

## Condition: Onus of Battle

**[Onus of Battle](../../conditions/onus-of-battle.md)**

Duration: 3 turns

- Affected entity can immediately use a [Reaction](../../core-rules/resources.md) to make a weapon attack.

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Commander's Strike](../passive/commanders-strike-passive-feature.md)

Granted by items:

- [Duke Ravengard's Longsword](../../equipment/weapons/duke-ravengards-longsword.md) (Recharge: [Short rest](../../core-rules/resting.md))
- [Ravengard's Scourger](../../equipment/weapons/ravengards-scourger.md) (Recharge: [Short rest](../../core-rules/resting.md))

## Notes

- [Onus of Battle](../../conditions/onus-of-battle.md) ends immediately after the granted attack is made, even if it misses.
- The granted attack must be a melee weapon attack and cannot be ranged or an unarmed strike.
- Commander's Strike triggers [Extra Attack](../passive/extra-attack.md) for the character using this manoeuvre.
  - The weapon attack given to an ally does *not* trigger extra attack, since it does not cost an [Action](../../core-rules/resources.md).
- Best used on a character that can make strong weapon attacks, such as a [Paladin](../../classes/paladin.md) or a [Rogue](../../classes/rogue.md). Note, however, that under most circumstances, Rogues only get one [sneak attack](sneak-attack-melee.md) (typically on their turn) per combat round. So granting a Rogue an extra attack here usually does not afford the desired extra sneak attack damage.
