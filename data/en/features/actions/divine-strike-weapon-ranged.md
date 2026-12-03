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

> This article is about the ranged version. For the melee version, see [Divine Strike: Weapon (Melee)](divine-strike-weapon-melee.md). For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Weapon (Ranged)** is a [War Domain](../../classes/subclasses/war-domain.md) cleric weapon action and reaction; it deals extra damage upon a ranged weapon strike.

## Description

Deal an additional 1d8 [Weapon](../../equipment/weapons/weapons.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Weapon](../../equipment/weapons/weapons.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_DivineStrike_Ranged_War`

Spell flags

CanDualWield, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Reaction: Divine Strike: Weapon (Ranged)

Divine Strike: Weapon (Ranged)

Deal an additional 1d8 [Weapon](../../equipment/weapons/weapons.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_RangedWeapon`

## Reaction: Divine Strike on Critical: Weapon (Ranged)

Divine Strike on Critical: Weapon (Ranged)

Deal an additional 2d8 [Weapon](../../equipment/weapons/weapons.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_DivineStrike_RangedWeapon_Critical`

## How to learn

This spell is a variation of:<br>[Divine Strike: Weapon](divine-strike-weapon.md)

## Notes

- The bonus damage of this attack matches the main-hand weapon damage. This usually means [Piercing](../../core-rules/damage-types/piercing.md) damage, but it can also be [Force](../../core-rules/damage-types/force.md) with the [Ne'er Misser](../../equipment/weapons/neer-misser.md). The main-hand weapon's damage type is used even if the triggering attack was made with an offhand weapon.
- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.

## Bugs

- When wielding two [Hand Crossbows](../../equipment/other/hand-crossbows.md) and Dual Wielding toggle enabled, this attack consumes both an [Action](../../core-rules/resources.md) and [Bonus Action](../../core-rules/resources.md), but the offhand attack is not performed.
- This attack deals non-magical damage when used as an action, but deals magical damage when used as a post-strike reaction.
