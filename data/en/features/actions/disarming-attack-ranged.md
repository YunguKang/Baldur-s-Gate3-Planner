---
id: disarming-attack-ranged
title_en: Disarming Attack (Ranged)
section: features/actions
source_url: https://bg3.wiki/wiki/Disarming_Attack_(Ranged)
source_revision: 448411
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Strength saving throws
- Actions which use weapon action DC
- Ranged weapon attacks
- Actions
- Combat manoeuvres
uids:
- Projectile_DisarmingAttack
properties:
  Cost: Action
  Cost on hit: Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - 'Ranged Weapon Attack Roll (On Miss: Does not spend Superiority Dice.)'
  - STR Save (Weapon action DC)
  - 'Range: Normal weapon range'
  - 'Targets: Creature wielding a weapon'
---

# Disarming Attack (Ranged)

> This article is about the ranged weapon action. For the melee version, see [Disarming Attack (Melee)](disarming-attack-melee.md). For the passive feature that grants both class actions, see [Disarming Attack](../passive/disarming-attack.md).

**Disarming Attack (Ranged)** is a [Battle Master](../../classes/subclasses/battle-master.md) [fighter](../../classes/fighter.md) class action. This combat manoeuvre allows the Battle Master to deal damage to enemies with ranged weapons and possibly make them drop their [weapons](../../equipment/weapons/weapons.md).

## Description

Focus your shot on your foe's hands and possibly force them to drop the weapons they are holding.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Superiority Die](../other/superiority-die.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md) (On Miss: Does not spend [Superiority Dice](../other/superiority-die.md).)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range
  - Targets: Creature wielding a weapon

## At higher levels

At level 10 with [Improved Combat Superiority](../passive/improved-combat-superiority.md) the damage bonus increases from 1d8 to 1d10.

## Technical details

UID

`Projectile_DisarmingAttack`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Weapon Dropped!

**[Weapon Dropped!](../../conditions/weapon-dropped.md)**

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- An enemy has made you drop your weapon to the ground.

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Disarming Attack](../passive/disarming-attack.md)
