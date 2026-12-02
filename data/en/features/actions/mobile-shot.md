---
id: mobile-shot
title_en: Mobile Shot
section: features/actions
source_url: https://bg3.wiki/wiki/Mobile_Shot
source_revision: 373990
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Bonus actions
- Sources of Piercing damage
- Bugs
uids:
- Projectile_MobileShooting
properties:
  Cost: Bonus Action
  'Damage: 1~6 + modifiers': 1d6 + Dexterity modifier Piercing
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: 15 m (50 ft)'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Mobile Shot

**Mobile Shot** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](https://bg3.wiki/wiki/Proficient) in and wielding a [hand crossbow](https://bg3.wiki/wiki/Hand_Crossbows) in their main hand.

## Description

After using [Dash](https://bg3.wiki/wiki/Dash) or [Disengage](https://bg3.wiki/wiki/Disengage) this turn, you can make a ranged attack as a bonus action.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage: 1~6 + modifiers**: 1d6 + [Dexterity modifier](https://bg3.wiki/wiki/Dexterity#Dexterity_modifier_chart) [Piercing](https://bg3.wiki/wiki/Piercing)
- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 15 m (50 ft)
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Projectile_MobileShooting`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Granted by wielding the following weapon types with [proficiency](https://bg3.wiki/wiki/Proficiency):

- [Hand Crossbows](https://bg3.wiki/wiki/Hand_Crossbows)

## Bugs

- This action is not usable after dashing multiple times in a round.
