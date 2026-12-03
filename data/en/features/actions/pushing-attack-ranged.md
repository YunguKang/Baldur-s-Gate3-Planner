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

> This article is about the ranged weapon action. For the melee version, see [Pushing Attack (Melee)](pushing-attack-melee.md). For the passive feature that grants both weapon actions, see [Pushing Attack](../passive/pushing-attack.md). For the Titanstring Bow ability, see, see [Pushing Attack (Titanstring Bow)](pushing-attack-titanstring-bow.md).

**Pushing Attack (Ranged)** is a [Battle Master](../../classes/subclasses/battle-master.md) [Fighter](../../classes/fighter.md) class action. This combat manoeuvre allows the Fighter to deal damage to enemies with Ranged Weapons and push them away.

## Description

Spend a superiority die to deal an additional 1d8 [Physical](../../core-rules/damage.md) damage and possibly push the target back 4.5 m (15 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Superiority Die](../other/superiority-die.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md) (On Miss: Does not spend [Superiority Dice](../other/superiority-die.md).)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md)
  - Range: Normal weapon range
  - Pushes: 5 m (17 ft)

## Technical details

UID

`Projectile_MAG_PushingAttack`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Pushing Attack](../passive/pushing-attack.md)

## Notes

- The knockback is a separate [Weapon Action DC](../../core-rules/dice-rolls.md) [Strength](../../core-rules/abilities/strength.md) [Saving Throw](../../core-rules/saving-throws.md) that can fail even if the attack roll succeeds.
