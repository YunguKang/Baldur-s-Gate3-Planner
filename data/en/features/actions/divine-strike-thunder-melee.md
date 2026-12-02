---
id: divine-strike-thunder-melee
title_en: 'Divine Strike: Thunder (Melee)'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Thunder_(Melee)
source_revision: 417840
source_lastmod: '2026-11-28T13:28:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Thunder damage
- Bugs
uids:
- Target_DivineStrike_Melee_Tempest
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Thunder
  Details:
  - Melee Weapon Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Divine Strike: Thunder (Melee)

> This article is about the melee version. For the ranged version, see [Divine Strike: Thunder (Ranged)](https://bg3.wiki/wiki/Divine_Strike:_Thunder_(Ranged)). For general information about the feature, see [Divine Strike](https://bg3.wiki/wiki/Divine_Strike).

**Divine Strike: Thunder (Melee)** is a [Tempest Domain](https://bg3.wiki/wiki/Tempest_Domain) cleric weapon action and reaction that deals extra thunder damage upon a melee weapon strike.

## Description

Once per turn deal 1d8 [Thunder](https://bg3.wiki/wiki/Thunder) in addition to your weapon's damage when you make a melee attack.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Thunder](https://bg3.wiki/wiki/Thunder)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Melee_Tempest`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## How to learn

This spell is a variation of:<br>[Divine Strike: Thunder](https://bg3.wiki/wiki/Divine_Strike:_Thunder)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](https://bg3.wiki/wiki/Resources#Reaction)), similar to [Divine Smite](https://bg3.wiki/wiki/Divine_Smite).
- Refer to [Divine Strike](https://bg3.wiki/wiki/Divine_Strike) for details about this family of weapon actions.

## Bugs

- This attack is not correctly marked with a thunder `DamageType` flag, which means it does not trigger certain effects which check for thunder damage, most notably [Destructive Wrath](https://bg3.wiki/wiki/Destructive_Wrath).
