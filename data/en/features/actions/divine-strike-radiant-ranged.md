---
id: divine-strike-radiant-ranged
title_en: 'Divine Strike: Radiant (Ranged)'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Radiant_(Ranged)
source_revision: 417838
source_lastmod: '2026-11-28T13:28:07Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
- Sources of Radiant damage
- Bugs
uids:
- Projectile_DivineStrike_Ranged_Life
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Radiant
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Divine Strike: Radiant (Ranged)

> This article is about the ranged version. For the melee version, see [Divine Strike: Radiant (Melee)](https://bg3.wiki/wiki/Divine_Strike:_Radiant_(Melee)). For general information about the feature, see [Divine Strike](https://bg3.wiki/wiki/Divine_Strike).

**Divine Strike: Radiant (Ranged)** is a [Life Domain](https://bg3.wiki/wiki/Life_Domain) cleric weapon action and reaction that deals extra radiant damage upon a ranged weapon strike.

## Description

Deal an additional 1d8 [Radiant](https://bg3.wiki/wiki/Radiant).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Radiant](https://bg3.wiki/wiki/Radiant)
- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_DivineStrike_Ranged_Life`

Spell flags

CanDualWield, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

This spell is a variation of:<br>[Divine Strike: Radiant](https://bg3.wiki/wiki/Divine_Strike:_Radiant)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](https://bg3.wiki/wiki/Resources#Reaction)), similar to [Divine Smite](https://bg3.wiki/wiki/Divine_Smite).
- Refer to [Divine Strike](https://bg3.wiki/wiki/Divine_Strike) for details about this family of weapon actions.

## Bugs

- When wielding two [Hand Crossbows](https://bg3.wiki/wiki/Hand_Crossbows) and Dual Wielding toggle enabled, this attack will consume both an [Action](https://bg3.wiki/wiki/Resources#Action) and [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action), but the offhand attack will not be performed.
