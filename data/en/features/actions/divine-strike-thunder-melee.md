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

> This article is about the melee version. For the ranged version, see [Divine Strike: Thunder (Ranged)](divine-strike-thunder-ranged.md). For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Thunder (Melee)** is a [Tempest Domain](../../classes/subclasses/tempest-domain.md) cleric weapon action and reaction that deals extra thunder damage upon a melee weapon strike.

## Description

Once per turn deal 1d8 [Thunder](../../core-rules/damage-types/thunder.md) in addition to your weapon's damage when you make a melee attack.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Melee_Tempest`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

This spell is a variation of:<br>[Divine Strike: Thunder](divine-strike-thunder.md)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.

## Bugs

- This attack is not correctly marked with a thunder `DamageType` flag, which means it does not trigger certain effects which check for thunder damage, most notably [Destructive Wrath](../passive/destructive-wrath.md).
