---
id: menacing-attack-melee
title_en: Menacing Attack (Melee)
section: features/actions
source_url: https://bg3.wiki/wiki/Menacing_Attack_(Melee)
source_revision: 444616
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Wisdom saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Combat manoeuvres
uids:
- Target_MenacingAttack
properties:
  Cost: Action
  Cost on hit: Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - 'Melee Weapon Attack Roll (On Miss: Does not spend Superiority Dice.)'
  - WIS Save (Weapon action DC)
  - 'Range: Normal weapon range'
---

# Menacing Attack (Melee)

> This article is about the melee weapon action. For the ranged version, see [Menacing Attack (Ranged)](menacing-attack-ranged.md). For the passive feature that grants both weapon actions, see [Menacing Attack](../passive/menacing-attack.md). For the version granted by the Bonespike Helmet, see [Menacing Attack (Bonespike Helmet)](menacing-attack-bonespike-helmet.md).

**Menacing Attack (Melee)** is a [Battle Master](../../classes/subclasses/battle-master.md) weapon action. This combat manoeuvre allows the fighter to possibly frighten a target with a melee weapon attack.

## Description

Possibly [Frighten](../../conditions/frightened.md) your target. They'll have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md) and be unable to move.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Superiority Die](../other/superiority-die.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md) (On Miss: Does not spend [Superiority Dice](../other/superiority-die.md).)
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range

## Technical details

UID

`Target_MenacingAttack`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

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

## Notes

- The [Bonespike Helmet](../../equipment/headwear/bonespike-helmet.md) grants a [variant of this attack](menacing-attack-bonespike-helmet.md) that does not use [Superiority Dice](../other/superiority-die.md).
