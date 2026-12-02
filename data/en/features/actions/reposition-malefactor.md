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

> This article is about the version granted by the Hellfire Engine Crossbow. For the class action used by Steel Watchers, see [Reposition Malefactor (Steel Watcher)](https://bg3.wiki/wiki/Reposition_Malefactor_(Steel_Watcher)).

**Reposition Malefactor** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to users of the [Hellfire Engine Crossbow](https://bg3.wiki/wiki/Hellfire_Engine_Crossbow) that deals damage and pulls enemies closer to the user.

## Description

Pulls the creature 9 m (30 ft) closer to you.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: 1/2 Normal weapon damage
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 15)
  - Range: Normal weapon range

## Technical details

UID

`Target_MAG_RetrievingShot`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Granted by items:

- [Hellfire Engine Crossbow](https://bg3.wiki/wiki/Hellfire_Engine_Crossbow)

## Notes

- Reposition Malefactor does not use an [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) to determine if it hits. As a consequence, it does not qualify for [Extra Attack](https://bg3.wiki/wiki/Extra_Attack).
- Unlike most weapon actions, Reposition Malefactor does not have a cooldown.

## Bugs

- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](https://bg3.wiki/wiki/Arcane_Synergy)
  - [Gloves of Archery](https://bg3.wiki/wiki/Gloves_of_Archery)
  - [Hunter's Mark](https://bg3.wiki/wiki/Hunter%27s_Mark)
  - [Sharpshooter: All In](https://bg3.wiki/wiki/Sharpshooter:_All_In)
  - [Titanstring Bow](https://bg3.wiki/wiki/Titanstring_Bow)
