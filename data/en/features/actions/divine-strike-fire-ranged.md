---
id: divine-strike-fire-ranged
title_en: 'Divine Strike: Fire (Ranged)'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Fire_(Ranged)
source_revision: 417826
source_lastmod: '2026-11-28T13:28:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
- Sources of Fire damage
- Bugs
uids:
- Projectile_DivineStrike_Ranged_Nature_Fire
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Fire
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Divine Strike: Fire (Ranged)

> This article is about the ranged version. For the melee version, see [Divine Strike: Fire (Melee)](divine-strike-fire-melee.md). For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Fire (Ranged)** is a [Nature Domain](../../classes/subclasses/nature-domain.md) cleric weapon action and reaction that deals extra fire damage upon a ranged weapon strike.

## Description

Deal an additional 1d8 [Fire](../../core-rules/damage-types/fire.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_DivineStrike_Ranged_Nature_Fire`

Spell flags

CanDualWield, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

This spell is a variation of:<br>[Divine Strike: Elemental Fury](divine-strike-elemental-fury.md)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.

## Bugs

- When wielding two [Hand Crossbows](../../equipment/other/hand-crossbows.md) and Dual Wielding toggle enabled, this attack will consume both an [Action](../../core-rules/resources.md) and [Bonus Action](../../core-rules/resources.md), but the offhand attack will not be performed.
