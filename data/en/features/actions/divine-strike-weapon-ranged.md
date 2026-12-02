---
id: divine-strike-weapon-ranged
title_en: 'Divine Strike: Weapon (Ranged)'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Weapon_(Ranged)
source_revision: 425356
source_lastmod: '2026-11-28T13:28:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Weapon actions
- Ranged weapon attacks
- Actions
- Bugs
uids:
- Projectile_DivineStrike_Ranged_War
- Interrupt_DivineStrike_RangedWeapon
- Interrupt_DivineStrike_RangedWeapon_Critical
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Weapon
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Divine Strike: Weapon (Ranged)

> This article is about the ranged version. For the melee version, see [Divine Strike: Weapon (Melee)](https://bg3.wiki/wiki/Divine_Strike:_Weapon_(Melee)). For general information about the feature, see [Divine Strike](https://bg3.wiki/wiki/Divine_Strike).

**Divine Strike: Weapon (Ranged)** is a [War Domain](https://bg3.wiki/wiki/War_Domain) cleric weapon action and reaction; it deals extra damage upon a ranged weapon strike.

## Description

Deal an additional 1d8 [Weapon](https://bg3.wiki/wiki/Weapon).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Weapon](https://bg3.wiki/wiki/Weapon)
- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_DivineStrike_Ranged_War`

Spell flags

CanDualWield, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Reaction: Divine Strike: Weapon (Ranged)

Divine Strike: Weapon (Ranged)

Deal an additional 1d8 [Weapon](https://bg3.wiki/wiki/Weapon).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_RangedWeapon`

## Reaction: Divine Strike on Critical: Weapon (Ranged)

Divine Strike on Critical: Weapon (Ranged)

Deal an additional 2d8 [Weapon](https://bg3.wiki/wiki/Weapon).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_RangedWeapon_Critical`

## How to learn

This spell is a variation of:<br>[Divine Strike: Weapon](https://bg3.wiki/wiki/Divine_Strike:_Weapon)

## Notes

- The bonus damage of this attack matches the main-hand weapon damage. This usually means [Piercing](https://bg3.wiki/wiki/Piercing) damage, but it can also be [Force](https://bg3.wiki/wiki/Force) with the [Ne'er Misser](https://bg3.wiki/wiki/Ne%27er_Misser). The main-hand weapon's damage type is used even if the triggering attack was made with an offhand weapon.
- This action can be triggered as a post-strike reaction (without spending a [Reaction](https://bg3.wiki/wiki/Resources#Reaction)), similar to [Divine Smite](https://bg3.wiki/wiki/Divine_Smite).
- Refer to [Divine Strike](https://bg3.wiki/wiki/Divine_Strike) for details about this family of weapon actions.

## Bugs

- When wielding two [Hand Crossbows](https://bg3.wiki/wiki/Hand_Crossbows) and Dual Wielding toggle enabled, this attack consumes both an [Action](https://bg3.wiki/wiki/Resources#Action) and [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action), but the offhand attack is not performed.
- This attack deals non-magical damage when used as an action, but deals magical damage when used as a post-strike reaction.
