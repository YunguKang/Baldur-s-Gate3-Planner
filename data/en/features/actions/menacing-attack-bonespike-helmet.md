---
id: menacing-attack-bonespike-helmet
title_en: Menacing Attack (Bonespike Helmet)
section: features/actions
source_url: https://bg3.wiki/wiki/Menacing_Attack_(Bonespike_Helmet)
source_revision: 444216
source_lastmod: '2026-11-28T13:28:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Wisdom saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Bugs
uids:
- Target_MAG_MenacingAttack
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Weapon
  Details:
  - Melee Weapon Attack Roll
  - WIS Save (Weapon action DC)
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# Menacing Attack (Bonespike Helmet)

> This article is about the version of Menacing Attack provided by Bonespike Helmet. For the Battle Master manoeuvre, see [Menacing Attack](../passive/menacing-attack.md).

**Menacing Attack (Melee)** is a weapon action granted by the [Bonespike Helmet](../../equipment/headwear/bonespike-helmet.md). It is a variant of the [Battle Master manoeuvre](https://bg3.wiki/wiki/Menacing_Attack_(Melee)) of the same name. This version does not consume [Superiority Dice](../other/superiority-die.md) and is instead limited to being used once per turn. It also can only be used with melee weapons.

## Description

Possibly [Frighten](../../conditions/frightened.md) your target. They'll have [Disadvantage](../../core-rules/advantage.md) on [ability checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md) and be unable to move.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Weapon](../../equipment/weapons/weapons.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range
  - Recharge: Per turn

## Technical details

UID

`Target_MAG_MenacingAttack`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Granted by items:

- [Bonespike Helmet](../../equipment/headwear/bonespike-helmet.md)

## Bugs

- This action does not use Superiority Dice at any time, contrary to the in-game tooltip stating "On Miss: Does not spend Superiority Dice."
