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

> This article is about the melee version. For the ranged version, see [Divine Strike: Radiant (Ranged)](divine-strike-radiant-ranged.md). For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Radiant (Melee)** is a [Life Domain](../../classes/subclasses/life-domain.md) cleric weapon action and reaction that deals extra radiant damage upon a melee weapon strike.

## Description

Hew into a foe with your weapon as it flames with an exquisite radiance.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Melee_Life`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

This spell is a variation of:<br>[Divine Strike: Radiant](divine-strike-radiant.md)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.

## Bugs

- This attack is not correctly marked with a radiant `DamageType` flag, which means it does not trigger certain effects which check for radiant damage.
