---
id: divine-strike-fire-melee
title_en: 'Divine Strike: Fire (Melee)'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Fire_(Melee)
source_revision: 417825
source_lastmod: '2026-11-28T13:28:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Fire damage
- Bugs
uids:
- Target_DivineStrike_Melee_Nature_Fire
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Fire
  Details:
  - Melee Weapon Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Divine Strike: Fire (Melee)

> This article is about the melee version. For the ranged version, see [Divine Strike: Fire (Ranged)](https://bg3.wiki/wiki/Divine_Strike:_Fire_(Ranged)). For general information about the feature, see [Divine Strike](https://bg3.wiki/wiki/Divine_Strike).

**Divine Strike: Fire (Melee)** is a [Nature Domain](https://bg3.wiki/wiki/Nature_Domain) cleric weapon action and reaction that deals extra fire damage upon a melee weapon strike.

## Description

Once per turn deal 1d8 [Fire](https://bg3.wiki/wiki/Fire) in addition to your weapon's damage when you make a melee attack.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Melee_Nature_Fire`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## How to learn

This spell is a variation of:<br>[Divine Strike: Elemental Fury](https://bg3.wiki/wiki/Divine_Strike:_Elemental_Fury)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](https://bg3.wiki/wiki/Resources#Reaction)), similar to [Divine Smite](https://bg3.wiki/wiki/Divine_Smite).
- Refer to [Divine Strike](https://bg3.wiki/wiki/Divine_Strike) for details about this family of weapon actions.

## Bugs

- This attack is not correctly marked with a fire `DamageType` flag, which means it does not trigger certain effects which check for fire damage.
