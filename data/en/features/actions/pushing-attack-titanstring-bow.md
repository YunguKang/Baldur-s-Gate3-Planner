---
id: pushing-attack-titanstring-bow
title_en: Pushing Attack (Titanstring Bow)
section: features/actions
source_url: https://bg3.wiki/wiki/Pushing_Attack_(Titanstring_Bow)
source_revision: 422052
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Weapon actions
- Strength saving throws
- Actions which use weapon action DC
- Actions
- Bugs
- Actions that push or pull
uids:
- Projectile_MAG_PushingAttack
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Attack Roll
  - STR Save (Weapon action DC)
  - 'Range: Normal weapon range'
  - 'Pushes: 5 m (17 ft)'
  - 'Recharge: Short rest'
---

# Pushing Attack (Titanstring Bow)

> See also: [Pushing Attack (Melee)](https://bg3.wiki/wiki/Pushing_Attack_(Melee)) and [Pushing Attack (Ranged)](https://bg3.wiki/wiki/Pushing_Attack_(Ranged))

**Pushing Attack (Ranged)** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters wielding the [Titanstring Bow](../../equipment/weapons/titanstring-bow.md). It is a variant of the [Battle Master manoeuvre](https://bg3.wiki/wiki/Pushing_Attack_(Ranged)) of the same name. This version does not consume [Superiority Dice](../other/superiority-die.md).

## Description

Pushes your target back 4.5 m (15 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range
  - Pushes: 5 m (17 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Projectile_MAG_PushingAttack`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Granted by items:

- [Titanstring Bow](../../equipment/weapons/titanstring-bow.md)

## Notes

- The knockback is a separate [Weapon Action DC](../../core-rules/dice-rolls.md) [Strength](../../core-rules/abilities/strength.md) [Saving Throw](../../core-rules/saving-throws.md) which can fail even if the attack roll succeeds.
- This weapon action can still be used even if the wielder is not proficient with Longbows.

## Bugs

- Despite the game's tooltip mentioning Superiority Dice, this ability neither requires nor consumes them.
