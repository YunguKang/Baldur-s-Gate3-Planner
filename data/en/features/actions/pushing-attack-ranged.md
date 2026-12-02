---
id: pushing-attack-ranged
title_en: Pushing Attack (Ranged)
section: features/actions
source_url: https://bg3.wiki/wiki/Pushing_Attack_(Ranged)
source_revision: 444254
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Weapon actions
- Strength saving throws
- Actions
- Combat manoeuvres
- Actions that push or pull
uids:
- Projectile_MAG_PushingAttack
properties:
  Cost: Action
  Cost on hit: Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - 'Attack Roll (On Miss: Does not spend Superiority Dice.)'
  - STR Save
  - 'Range: Normal weapon range'
  - 'Pushes: 5 m (17 ft)'
---

# Pushing Attack (Ranged)

> This article is about the ranged weapon action. For the melee version, see [Pushing Attack (Melee)](https://bg3.wiki/wiki/Pushing_Attack_(Melee)). For the passive feature that grants both weapon actions, see [Pushing Attack](https://bg3.wiki/wiki/Pushing_Attack). For the Titanstring Bow ability, see, see [Pushing Attack (Titanstring Bow)](https://bg3.wiki/wiki/Pushing_Attack_(Titanstring_Bow)).

**Pushing Attack (Ranged)** is a [Battle Master](https://bg3.wiki/wiki/Battle_Master) [Fighter](https://bg3.wiki/wiki/Fighter) class action. This combat manoeuvre allows the Fighter to deal damage to enemies with Ranged Weapons and push them away.

## Description

Spend a superiority die to deal an additional 1d8 [Physical](https://bg3.wiki/wiki/Physical) damage and possibly push the target back 4.5 m (15 ft).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Superiority Die](https://bg3.wiki/wiki/Superiority_Die)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) (On Miss: Does not spend [Superiority Dice](https://bg3.wiki/wiki/Superiority_Die).)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: Normal weapon range
  - Pushes: 5 m (17 ft)

## Technical details

UID

`Projectile_MAG_PushingAttack`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Classes:

- Class level 3: [Battle Master](https://bg3.wiki/wiki/Battle_Master)

Granted by features:

- [Pushing Attack](https://bg3.wiki/wiki/Pushing_Attack)

## Notes

- The knockback is a separate [Weapon Action DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) [Strength](https://bg3.wiki/wiki/Strength) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) that can fail even if the attack roll succeeds.
