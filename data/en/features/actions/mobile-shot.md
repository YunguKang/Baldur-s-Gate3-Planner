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

**Mobile Shot** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](../../core-rules/proficiency.md) in and wielding a [hand crossbow](../../equipment/other/hand-crossbows.md) in their main hand.

## Description

After using [Dash](dash.md) or [Disengage](disengage.md) this turn, you can make a ranged attack as a bonus action.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 1~6 + modifiers**: 1d6 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: 15 m (50 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Projectile_MobileShooting`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Granted by wielding the following weapon types with [proficiency](../../core-rules/proficiency.md):

- [Hand Crossbows](../../equipment/other/hand-crossbows.md)

## Bugs

- This action is not usable after dashing multiple times in a round.
