---
id: feinting-attack
title_en: Feinting Attack
section: features/actions
source_url: https://bg3.wiki/wiki/Feinting_Attack
source_revision: 448884
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Bonus actions
- Combat manoeuvres
uids:
- Target_FeintingAttack
properties:
  Cost: Action
  Cost on hit: Bonus Action + Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
---

# Feinting Attack

**Feinting Attack** is a [Battle Master](../../classes/subclasses/battle-master.md) fighter weapon action. This combat manoeuvre allows the Battle Master to make an attack with [Advantage](../../core-rules/advantage.md) with a bit of additional damage by expending a Superiority Die and both an action and bonus action.

## Description

Use both your action and bonus action on a turn to attack a target with [Advantage](../../core-rules/advantage.md) and bonus damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Bonus Action](../../core-rules/resources.md) + [Superiority Die](../other/superiority-die.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range

## At higher levels

At level 10 with [Improved Combat Superiority](../passive/improved-combat-superiority.md) the damage bonus increases from 1d8 to 1d10.

## Technical details

UID

`Target_FeintingAttack`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Feinting Attack](../passive/feinting-attack-passive-feature.md)

## Notes

- Feinting Attack applies only to melee weapon attacks and does not have a corresponding action for ranged weapons.
