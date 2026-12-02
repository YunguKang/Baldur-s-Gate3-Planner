---
id: divine-strike-cold-melee
title_en: 'Divine Strike: Cold (Melee)'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Cold_(Melee)
source_revision: 417821
source_lastmod: '2026-11-28T13:28:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Cold damage
- Bugs
uids:
- Target_DivineStrike_Melee_Nature_Cold
- Interrupt_DivineStrike_Cold
- Interrupt_DivineStrike_Cold_Critical
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Cold
  Details:
  - Melee Weapon Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Divine Strike: Cold (Melee)

> This article is about the melee version. For the ranged version, see [Divine Strike: Cold (Ranged)](divine-strike-cold-ranged.md). For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Cold (Melee)** is a [Nature Domain](../../classes/subclasses/nature-domain.md) cleric weapon action that deals extra cold damage upon a melee weapon strike.

## Description

Once per turn deal 1d8 [Cold](../../core-rules/damage-types/cold.md) in addition to your weapon's damage when you make a melee attack.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Melee_Nature_Cold`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Reaction: Divine Strike: Cold

[Divine Strike: Cold](https://bg3.wiki/wiki/Divine_Strike:_Cold)

Deal an additional 1d8 [Cold](../../core-rules/damage-types/cold.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_Cold`

## Reaction: Divine Strike on Critical: Cold

[Divine Strike on Critical: Cold](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Cold)

Deal an additional 2d8 [Cold](../../core-rules/damage-types/cold.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_Cold_Critical`

## How to learn

This spell is a variation of:<br>[Divine Strike: Elemental Fury](divine-strike-elemental-fury.md)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.

## Bugs

- This attack is not correctly marked with a cold `DamageType` flag, which means it does not trigger certain effects which check for cold damage.
