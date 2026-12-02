---
id: divine-strike-poison
title_en: 'Divine Strike: Poison'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Poison
source_revision: 425384
source_lastmod: '2026-11-28T13:25:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Actions with unspecified attack roll type
- Weapon actions
- Actions
- Sources of Poison damage
uids:
- Target_DivineStrike_Trickery_Container
- Interrupt_DivineStrike_Poison
- Interrupt_DivineStrike_Poison_Critical
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Poison
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# Divine Strike: Poison

> This article is about the Trickery Domain versions of actions. For general information about the feature, see [Divine Strike](https://bg3.wiki/wiki/Divine_Strike).

**Divine Strike: Poison** is a [Trickery Domain](https://bg3.wiki/wiki/Trickery_Domain) cleric weapon action and reaction that deals extra poison damage upon a weapon strike (either melee or ranged).

## Description

Once per turn deal 1d8 [Poison](https://bg3.wiki/wiki/Poison) in addition to your weapon's damage when you make a melee attack.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Poison](https://bg3.wiki/wiki/Poison)
- **Details**
  - [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: Normal weapon range
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Trickery_Container`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Variants

- [Divine Strike: Poison (Melee)](https://bg3.wiki/wiki/Divine_Strike:_Poison_(Melee))
- [Divine Strike: Poison (Ranged)](https://bg3.wiki/wiki/Divine_Strike:_Poison_(Ranged))

## Reaction: Divine Strike: Poison

Divine Strike: Poison

Deal an additional 1d8 [Poison](https://bg3.wiki/wiki/Poison).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_Poison`

## Reaction: Divine Strike on Critical: Poison

[Divine Strike on Critical: Poison](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Poison)

Deal an additional 2d8 [Poison](https://bg3.wiki/wiki/Poison).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_Poison_Critical`

## How to learn

Classes:

- Class level 8: [Trickery Domain](https://bg3.wiki/wiki/Trickery_Domain)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](https://bg3.wiki/wiki/Resources#Reaction)), similar to [Divine Smite](https://bg3.wiki/wiki/Divine_Smite).
- Refer to [Divine Strike](https://bg3.wiki/wiki/Divine_Strike) for details about this family of weapon actions.
