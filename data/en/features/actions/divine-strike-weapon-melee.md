---
id: divine-strike-weapon-melee
title_en: 'Divine Strike: Weapon (Melee)'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Weapon_(Melee)
source_revision: 425362
source_lastmod: '2026-11-28T13:28:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Weapon actions
- Melee weapon attacks
- Actions
- Bugs
uids:
- Target_DivineStrike_Melee_War
- Interrupt_DivineStrike_MeleeWeapon
- Interrupt_DivineStrike_MeleeWeapon_Critical
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Weapon
  Details:
  - Melee Weapon Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Divine Strike: Weapon (Melee)

> This article is about the melee version. For the ranged version, see [Divine Strike: Weapon (Ranged)](https://bg3.wiki/wiki/Divine_Strike:_Weapon_(Ranged)). For general information about the feature, see [Divine Strike](https://bg3.wiki/wiki/Divine_Strike).

**Divine Strike: Weapon (Melee)** is a [War Domain](https://bg3.wiki/wiki/War_Domain) cleric weapon action and reaction; it deals extra weapon damage upon a melee weapon strike.

## Description

Once per turn deal 1d8 [Weapon](https://bg3.wiki/wiki/Weapon) in addition to your melee weapon damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Weapon](https://bg3.wiki/wiki/Weapon)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Melee_War`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Reaction: Divine Strike: Weapon (Melee)

Divine Strike: Weapon (Melee)

Deal an additional 1d8 [Weapon](https://bg3.wiki/wiki/Weapon).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_MeleeWeapon`

## Reaction: Divine Strike on Critical: Weapon (Melee)

Divine Strike on Critical: Weapon (Melee)

Deal an additional 2d8 [Weapon](https://bg3.wiki/wiki/Weapon).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_MeleeWeapon_Critical`

## How to learn

This spell is a variation of:<br>[Divine Strike: Weapon](https://bg3.wiki/wiki/Divine_Strike:_Weapon)

## Notes

- The bonus damage of this attack matches the main-hand weapon damage so it can deal a wide variety of damage types such as [Psychic](https://bg3.wiki/wiki/Psychic) with a [Shadow Blade](https://bg3.wiki/wiki/Shadow_Blade). The main-hand weapon's damage type is used even if the triggering attack was made with an offhand weapon.
- This action can be triggered as a post-strike reaction (without spending a [Reaction](https://bg3.wiki/wiki/Resources#Reaction)), similar to [Divine Smite](https://bg3.wiki/wiki/Divine_Smite).
- Refer to [Divine Strike](https://bg3.wiki/wiki/Divine_Strike) for details about this family of weapon actions.

## Bugs

- This attack deals non-magical damage when used as an [Action](https://bg3.wiki/wiki/Resources#Action), but deals magical damage when used as a post-strike [Reaction](https://bg3.wiki/wiki/Resources#Reaction).
  - Due to a coding mistake, when used as a post-strike reaction in [Honour Mode](https://bg3.wiki/wiki/Difficulty#Honour_mode) this attack deals non-magical damage.
