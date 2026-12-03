---
id: hamstring-shot
title_en: Hamstring Shot
section: features/actions
source_url: https://bg3.wiki/wiki/Hamstring_Shot
source_revision: 373853
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Ranged weapon attacks
- Actions
uids:
- Projectile_HamstringShot
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Ranged Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Hamstring Shot

**Hamstring Shot** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](../../core-rules/proficiency.md) in and wielding a [longbow](../../equipment/other/longbows.md) or [shortbow](../../equipment/other/shortbows.md) in their main hand.

## Description

Shoot an enemy in the thigh and possibly reduce their [movement speed](../../core-rules/resources.md) by 50%.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Projectile_HamstringShot`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Hamstrung

**[Hamstrung](../../conditions/hamstrung.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- [Movement Speed](../../core-rules/resources.md) reduced by 50%.
- Removed by healing.

## How to learn

Granted by wielding the following weapon types with [proficiency](../../core-rules/proficiency.md):

- [Longbows](../../equipment/other/longbows.md)
- [Shortbows](../../equipment/other/shortbows.md)
