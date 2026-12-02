---
id: divine-strike-radiant
title_en: 'Divine Strike: Radiant'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Radiant
source_revision: 425385
source_lastmod: '2026-11-28T13:24:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Actions with unspecified attack roll type
- Weapon actions
- Actions
- Sources of Radiant damage
uids:
- Target_DivineStrike_Life_Container
- Interrupt_DivineStrike_Radiant_Critical
- Interrupt_DivineStrike_Radiant_Critical
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Radiant
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# Divine Strike: Radiant

> This article is about the Life Domain versions of actions. For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Radiant** is a [Life Domain](../../classes/subclasses/life-domain.md) cleric weapon action and reaction that deals extra [Radiant](../../core-rules/damage-types/radiant.md) damage upon a weapon strike (either melee or ranged).

## Description

Strike a foe with your weapon as it becomes wreathed in gleaming radiance.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Life_Container`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Variants

- [Divine Strike: Radiant (Melee)](divine-strike-radiant-melee.md)
- [Divine Strike: Radiant (Ranged)](divine-strike-radiant-ranged.md)

## Reaction: Divine Strike: Radiant

Divine Strike: Radiant

Deal an additional 1d8 [Radiant](../../core-rules/damage-types/radiant.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_Radiant_Critical`

## Reaction: Divine Strike on Critical: Radiant

[Divine Strike on Critical: Radiant](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Radiant)

Deal an additional 2d8 [Radiant](../../core-rules/damage-types/radiant.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_Radiant_Critical`

## How to learn

Classes:

- Class level 8: [Life Domain](../../classes/subclasses/life-domain.md)

Used by creatures: [Hope](../../creatures/hope.md)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.
