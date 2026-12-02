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

**Pushing Attack (Ranged)** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters wielding the [Titanstring Bow](https://bg3.wiki/wiki/Titanstring_Bow). It is a variant of the [Battle Master manoeuvre](https://bg3.wiki/wiki/Pushing_Attack_(Ranged)) of the same name. This version does not consume [Superiority Dice](https://bg3.wiki/wiki/Superiority_Die).

## Description

Pushes your target back 4.5 m (15 ft).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: Normal weapon damage
- **Details**
  - [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))
  - Range: Normal weapon range
  - Pushes: 5 m (17 ft)
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UID

`Projectile_MAG_PushingAttack`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Granted by items:

- [Titanstring Bow](https://bg3.wiki/wiki/Titanstring_Bow)

## Notes

- The knockback is a separate [Weapon Action DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) [Strength](https://bg3.wiki/wiki/Strength) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) which can fail even if the attack roll succeeds.
- This weapon action can still be used even if the wielder is not proficient with Longbows.

## Bugs

- Despite the game's tooltip mentioning Superiority Dice, this ability neither requires nor consumes them.
