---
id: divine-strike-thunder
title_en: 'Divine Strike: Thunder'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Thunder
source_revision: 425386
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Actions with unspecified attack roll type
- Weapon actions
- Actions
- Sources of Thunder damage
uids:
- Target_DivineStrike_Tempest_Container
- Interrupt_DivineStrike_Thunder
- Interrupt_DivineStrike_Thunder_Critical
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Thunder
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# Divine Strike: Thunder

> This article is about the Tempest Domain versions of actions. For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Thunder** is a [Tempest Domain](../../classes/subclasses/tempest-domain.md) cleric weapon action and reaction that deals extra thunder damage upon a weapon strike (either melee or ranged).

## Description

Once per turn deal 1d8 [Thunder](../../core-rules/damage-types/thunder.md) in addition to your weapon's damage when you make a melee attack.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Tempest_Container`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Variants

- [Divine Strike: Thunder (Melee)](divine-strike-thunder-melee.md)
- [Divine Strike: Thunder (Ranged)](divine-strike-thunder-ranged.md)

## Reaction: Divine Strike: Thunder

Divine Strike: Thunder

Deal an additional 1d8 [Thunder](../../core-rules/damage-types/thunder.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_Thunder`

## Reaction: Divine Strike on Critical: Thunder

[Divine Strike on Critical: Thunder](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Thunder)

Deal an additional 2d8 [Thunder](../../core-rules/damage-types/thunder.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_Thunder_Critical`

## How to learn

Classes:

- Class level 8: [Tempest Domain](../../classes/subclasses/tempest-domain.md)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.
