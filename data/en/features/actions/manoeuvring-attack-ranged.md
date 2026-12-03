---
id: manoeuvring-attack-ranged
title_en: Manoeuvring Attack (Ranged)
section: features/actions
source_url: https://bg3.wiki/wiki/Manoeuvring_Attack_(Ranged)
source_revision: 448888
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
- Combat manoeuvres
uids:
- Projectile_ManeuveringAttack
properties:
  Cost: Action
  Cost on hit: Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: Normal weapon range'
---

# Manoeuvring Attack (Ranged)

> This article is about the ranged weapon action. For the melee version, see [Manoeuvring Attack (Melee)](manoeuvring-attack-melee.md). For the passive feature that grants both weapon actions, see [Manoeuvring Attack](../passive/manoeuvring-attack.md).

**Manoeuvring Attack (Ranged)** is a [Battle Master](../../classes/subclasses/battle-master.md) weapon action. After landing this melee attack, the Battle Master can grant an ally bonus [movement speed](../../core-rules/resources.md) and immunity to [opportunity attacks](../passive/opportunity-attack.md) for one turn.

## Description

Attack an enemy. On a hit, you can use [Forced Manoeuvre](forced-manoeuvre.md) on an ally, increasing their movement speed.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Superiority Die](../other/superiority-die.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range

## At higher levels

At level 10 with [Improved Combat Superiority](../passive/improved-combat-superiority.md) the damage bonus increases from 1d8 to 1d10.

## Technical details

UID

`Projectile_ManeuveringAttack`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Grants:

- [Forced Manoeuvre](forced-manoeuvre.md)

## Condition: Manoeuvring Attack

**[Manoeuvring Attack](../../conditions/manoeuvring-attack-condition.md)**

Duration: 1 turn

- Can use [Forced Manoeuvre](forced-manoeuvre.md).

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Manoeuvring Attack](../passive/manoeuvring-attack.md)
