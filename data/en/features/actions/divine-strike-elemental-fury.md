---
id: divine-strike-elemental-fury
title_en: 'Divine Strike: Elemental Fury'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Elemental_Fury
source_revision: 417823
source_lastmod: '2026-11-28T13:24:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Weapon actions
- Actions
uids:
- Target_DivineStrike_Nature_Container
- Interrupt_DivineStrike_Cold
- Interrupt_DivineStrike_Cold_Critical
- Interrupt_DivineStrike_Fire
- Interrupt_DivineStrike_Fire_Critical
- Interrupt_DivineStrike_Lightning
- Interrupt_DivineStrike_Lightning_Critical
properties:
  Cost: Action
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# Divine Strike: Elemental Fury

> This article is about the Nature Domain versions of actions. For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Elemental Fury** is a [Nature Domain](../../classes/subclasses/nature-domain.md) cleric weapon action and reaction that deals extra Cold, Fire, or Lightning damage upon a weapon strike (either melee or ranged).

## Description

Once per turn deal 1d8 [Cold](../../core-rules/damage-types/cold.md), 1d8 [Fire](../../core-rules/damage-types/fire.md) or 1d8 [Lightning](../../core-rules/damage-types/lightning.md) in addition to your weapon's damage when you make a melee attack.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Nature_Container`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Variants

- [Divine Strike: Cold (Melee)](divine-strike-cold-melee.md)
- [Divine Strike: Cold (Ranged)](divine-strike-cold-ranged.md)
- [Divine Strike: Fire (Melee)](divine-strike-fire-melee.md)
- [Divine Strike: Fire (Ranged)](divine-strike-fire-ranged.md)
- [Divine Strike: Lightning (Melee)](divine-strike-lightning-melee.md)
- [Divine Strike: Lightning (Ranged)](divine-strike-lightning-ranged.md)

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

## Reaction: Divine Strike: Fire

[Divine Strike: Fire](https://bg3.wiki/wiki/Divine_Strike:_Fire)

Deal an additional 1d8 [Fire](../../core-rules/damage-types/fire.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_Fire`

## Reaction: Divine Strike on Critical: Fire

[Divine Strike on Critical: Fire](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Fire)

Deal an additional 2d8 [Fire](../../core-rules/damage-types/fire.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_Fire_Critical`

## Reaction: Divine Strike: Lightning

[Divine Strike: Lightning](https://bg3.wiki/wiki/Divine_Strike:_Lightning)

Deal an additional 1d8 [Lightning](../../core-rules/damage-types/lightning.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_Lightning`

## Reaction: Divine Strike on Critical: Lightning

[Divine Strike on Critical: Lightning](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Lightning)

Deal an additional 2d8 [Lightning](../../core-rules/damage-types/lightning.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_Lightning_Critical`

## How to learn

Classes:

- Class level 8: [Nature Domain](../../classes/subclasses/nature-domain.md)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.
