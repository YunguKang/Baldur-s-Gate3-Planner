---
id: divine-strike-poison-melee
title_en: 'Divine Strike: Poison (Melee)'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Poison_(Melee)
source_revision: 417834
source_lastmod: '2026-11-28T13:28:07Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Poison damage
- Bugs
uids:
- Target_DivineStrike_Melee_Trickery
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Poison
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# Divine Strike: Poison (Melee)

> This article is about the melee version. For the ranged version, see [Divine Strike: Poison (Ranged)](divine-strike-poison-ranged.md). For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Poison (Melee)** is a [Trickery Domain](../../classes/subclasses/trickery-domain.md) cleric weapon action and reaction that deals extra poison damage upon a melee weapon strike.

## Description

Once per turn deal 1d8 [Poison](../../core-rules/damage-types/poison.md) in addition to your weapon's damage when you make a melee attack.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Poison](../../core-rules/damage-types/poison.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Melee_Trickery`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

This spell is a variation of:<br>[Divine Strike: Poison](divine-strike-poison.md)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.

## Bugs

- This attack is not correctly marked with a poison `DamageType` flag, which means it does not trigger certain effects which check for poison damage.
