---
id: divine-strike-radiant-melee
title_en: 'Divine Strike: Radiant (Melee)'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Radiant_(Melee)
source_revision: 417837
source_lastmod: '2026-11-28T13:28:07Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Radiant damage
- Bugs
uids:
- Target_DivineStrike_Melee_Life
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Radiant
  Details:
  - Melee Weapon Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Divine Strike: Radiant (Melee)

> This article is about the melee version. For the ranged version, see [Divine Strike: Radiant (Ranged)](https://bg3.wiki/wiki/Divine_Strike:_Radiant_(Ranged)). For general information about the feature, see [Divine Strike](https://bg3.wiki/wiki/Divine_Strike).

**Divine Strike: Radiant (Melee)** is a [Life Domain](https://bg3.wiki/wiki/Life_Domain) cleric weapon action and reaction that deals extra radiant damage upon a melee weapon strike.

## Description

Hew into a foe with your weapon as it flames with an exquisite radiance.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Radiant](https://bg3.wiki/wiki/Radiant)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Melee_Life`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## How to learn

This spell is a variation of:<br>[Divine Strike: Radiant](https://bg3.wiki/wiki/Divine_Strike:_Radiant)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](https://bg3.wiki/wiki/Resources#Reaction)), similar to [Divine Smite](https://bg3.wiki/wiki/Divine_Smite).
- Refer to [Divine Strike](https://bg3.wiki/wiki/Divine_Strike) for details about this family of weapon actions.

## Bugs

- This attack is not correctly marked with a radiant `DamageType` flag, which means it does not trigger certain effects which check for radiant damage.
