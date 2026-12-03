---
id: pushing-attack-melee
title_en: Pushing Attack (Melee)
section: features/actions
source_url: https://bg3.wiki/wiki/Pushing_Attack_(Melee)
source_revision: 448889
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Weapon actions
- Strength saving throws
- Actions which use weapon action DC
- Actions
- Combat manoeuvres
- Actions that push or pull
uids:
- Target_PushingAttack
properties:
  Cost: Action
  Cost on hit: Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - 'Attack Roll (On Miss: Does not spend Superiority Dice.)'
  - STR Save (Weapon action DC)
  - 'Range: Normal weapon range'
  - 'Pushes: 5 m (17 ft)'
---

# Pushing Attack (Melee)

> This article is about the melee weapon action. For the ranged version, see [Pushing Attack (Ranged)](pushing-attack-ranged.md). For the passive feature that grants both weapon actions, see [Pushing Attack](../passive/pushing-attack.md). For the Titanstring Bow ability, see, see [Pushing Attack (Titanstring Bow)](pushing-attack-titanstring-bow.md).

**Pushing Attack (Melee)** is a [Battle Master](../../classes/subclasses/battle-master.md) [fighter](../../classes/fighter.md) class action. This combat manoeuvre allows the Fighter to deal damage to enemies with Melee Weapons and push them away.

## Description

Spend a superiority die to deal an additional 1d8 [Physical](../../core-rules/damage.md) damage and possibly push the target back 4.5 m (15 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Superiority Die](../other/superiority-die.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md) (On Miss: Does not spend [Superiority Dice](../other/superiority-die.md).)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range
  - Pushes: 5 m (17 ft)

## At higher levels

At level 10 with [Improved Combat Superiority](../passive/improved-combat-superiority.md) the damage bonus increases to `1d10`

## Technical details

UID

`Target_PushingAttack`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Pushing Attack](../passive/pushing-attack.md)
