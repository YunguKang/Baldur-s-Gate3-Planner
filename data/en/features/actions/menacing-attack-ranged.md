---
id: menacing-attack-ranged
title_en: Menacing Attack (Ranged)
section: features/actions
source_url: https://bg3.wiki/wiki/Menacing_Attack_(Ranged)
source_revision: 444615
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Weapon actions
- Wisdom saving throws
- Actions which use weapon action DC
- Actions
- Combat manoeuvres
uids:
- Projectile_MenacingAttack
properties:
  Cost: Action
  Cost on hit: Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - 'Attack Roll (On Miss: Does not spend Superiority Dice.)'
  - WIS Save (Weapon action DC)
  - 'Range: Normal weapon range'
---

# Menacing Attack (Ranged)

> This article is about the ranged weapon action. For the melee version, see [Menacing Attack (Melee)](menacing-attack-melee.md). For the passive feature that grants both weapon actions, see [Menacing Attack](../passive/menacing-attack.md). For the version granted by the Bonespike Helmet, see [Menacing Attack (Bonespike Helmet)](menacing-attack-bonespike-helmet.md).

**Menacing Attack (Ranged)** is a [Battle Master](../../classes/subclasses/battle-master.md) weapon action. This combat manoeuvre allows the fighter to possibly frighten a target with a ranged weapon attack.

## Description

Possibly [Frightens](../../conditions/frightened.md) your target. They'll have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md) and they cannot move.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Superiority Die](../other/superiority-die.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md) (On Miss: Does not spend [Superiority Dice](../other/superiority-die.md).)
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range

## Technical details

UID

`Projectile_MenacingAttack`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Menacing Attack](../passive/menacing-attack.md)
