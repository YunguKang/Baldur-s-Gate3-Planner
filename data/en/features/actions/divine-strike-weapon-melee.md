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

> This article is about the melee version. For the ranged version, see [Divine Strike: Weapon (Ranged)](divine-strike-weapon-ranged.md). For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Weapon (Melee)** is a [War Domain](../../classes/subclasses/war-domain.md) cleric weapon action and reaction; it deals extra weapon damage upon a melee weapon strike.

## Description

Once per turn deal 1d8 [Weapon](../../equipment/weapons/weapons.md) in addition to your melee weapon damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Weapon](../../equipment/weapons/weapons.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Melee_War`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Reaction: Divine Strike: Weapon (Melee)

Divine Strike: Weapon (Melee)

Deal an additional 1d8 [Weapon](../../equipment/weapons/weapons.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_MeleeWeapon`

## Reaction: Divine Strike on Critical: Weapon (Melee)

Divine Strike on Critical: Weapon (Melee)

Deal an additional 2d8 [Weapon](../../equipment/weapons/weapons.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_MeleeWeapon_Critical`

## How to learn

This spell is a variation of:<br>[Divine Strike: Weapon](divine-strike-weapon.md)

## Notes

- The bonus damage of this attack matches the main-hand weapon damage so it can deal a wide variety of damage types such as [Psychic](../../core-rules/damage-types/psychic.md) with a [Shadow Blade](../../spells/level-2/shadow-blade.md). The main-hand weapon's damage type is used even if the triggering attack was made with an offhand weapon.
- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.

## Bugs

- This attack deals non-magical damage when used as an [Action](../../core-rules/resources.md), but deals magical damage when used as a post-strike [Reaction](../../core-rules/resources.md).
  - Due to a coding mistake, when used as a post-strike reaction in [Honour Mode](../../core-rules/difficulty.md) this attack deals non-magical damage.
