---
id: reposition-malefactor
title_en: Reposition Malefactor
section: features/actions
source_url: https://bg3.wiki/wiki/Reposition_Malefactor
source_revision: 422299
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions
- Bugs
uids:
- Target_MAG_RetrievingShot
properties:
  Cost: Action
  Damage: 1/2 Normal weapon damage
  Details:
  - DEX Save (DC 15)
  - 'Range: Normal weapon range'
---

# Reposition Malefactor

> This article is about the version granted by the Hellfire Engine Crossbow. For the class action used by Steel Watchers, see [Reposition Malefactor (Steel Watcher)](reposition-malefactor-steel-watcher.md).

**Reposition Malefactor** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to users of the [Hellfire Engine Crossbow](../../equipment/weapons/hellfire-engine-crossbow.md) that deals damage and pulls enemies closer to the user.

## Description

Pulls the creature 9 m (30 ft) closer to you.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: 1/2 Normal weapon damage
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)
  - Range: Normal weapon range

## Technical details

UID

`Target_MAG_RetrievingShot`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Granted by items:

- [Hellfire Engine Crossbow](../../equipment/weapons/hellfire-engine-crossbow.md)

## Notes

- Reposition Malefactor does not use an [Attack Roll](../../core-rules/attacks.md) to determine if it hits. As a consequence, it does not qualify for [Extra Attack](../passive/extra-attack.md).
- Unlike most weapon actions, Reposition Malefactor does not have a cooldown.

## Bugs

- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](../../conditions/arcane-synergy.md)
  - [Gloves of Archery](../../equipment/handwear/gloves-of-archery.md)
  - [Hunter's Mark](../../spells/level-1/hunters-mark.md)
  - [Sharpshooter: All In](../passive/sharpshooter-all-in.md)
  - [Titanstring Bow](../../equipment/weapons/titanstring-bow.md)
