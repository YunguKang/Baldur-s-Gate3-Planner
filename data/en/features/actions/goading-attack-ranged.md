---
id: goading-attack-ranged
title_en: Goading Attack (Ranged)
section: features/actions
source_url: https://bg3.wiki/wiki/Goading_Attack_(Ranged)
source_revision: 448891
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Wisdom saving throws
- Actions which use weapon action DC
- Ranged weapon attacks
- Actions
- Combat manoeuvres
- Bugs
uids:
- Projectile_GoadingAttack
properties:
  Cost: Action
  Cost on hit: Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - Ranged Weapon Attack Roll
  - WIS Save (Weapon action DC)
  - 'Range: Normal weapon range'
---

# Goading Attack (Ranged)

> This article is about the ranged weapon action. For the melee version, see [Goading Attack (Melee)](goading-attack-melee.md). For the passive feature that grants both weapon actions, see [Goading Attack](../passive/goading-attack.md).

**Goading Attack (Ranged)** is a [Battle Master](../../classes/subclasses/battle-master.md) weapon action. This combat manoeuvre allows the Battle Master to taunt another creature into attack it while doing a bit of extra damage.

## Description

Goad an enemy into attacking only you. It gains [Disadvantage](../../core-rules/advantage.md) on attack rolls against anyone but you.*[See: Bugs]*

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Superiority Die](../other/superiority-die.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range

## At higher levels

At level 10 with [Improved Combat Superiority](../passive/improved-combat-superiority.md) the damage bonus increases from 1d8 to 1d10.

## Technical details

UID

`Projectile_GoadingAttack`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Goaded (Goading Attack)

**[Goaded](../../conditions/goaded-goading-attack.md)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- [Disadvantage](../../core-rules/advantage.md) on Attack Rolls against targets other than the spellcaster.

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Goading Attack](../passive/goading-attack.md)

## Bugs

- The target has [Disadvantage](../../core-rules/advantage.md) on *all* attacks, even against the goading attacker.
