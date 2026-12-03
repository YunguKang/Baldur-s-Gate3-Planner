---
id: divine-strike-weapon
title_en: 'Divine Strike: Weapon'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Weapon
source_revision: 439186
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Weapon actions
- Actions
uids:
- Target_DivineStrike_War_Container
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Weapon
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# Divine Strike: Weapon

> This article is about the War Domain versions of actions. For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Weapon** is a [War Domain](../../classes/subclasses/war-domain.md) cleric weapon action and reaction that deals extra damage upon a weapon strike (either melee or ranged).

## Description

Once per turn deal 1d8 [Weapon](../../equipment/weapons/weapons.md) damage in addition to your weapon damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Weapon](../../equipment/weapons/weapons.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_War_Container`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsLinkedSpellContainer](../../spells/technical/islinkedspellcontainer-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Variants

- [Divine Strike: Weapon (Melee)](divine-strike-weapon-melee.md)
- [Divine Strike: Weapon (Ranged)](divine-strike-weapon-ranged.md)

## How to learn

Classes:

- Class level 8: [War Domain](../../classes/subclasses/war-domain.md)

## Notes

- The bonus damage of this attack matches the main-hand weapon damage so it can deal a wide variety of damage types such as [Force](../../core-rules/damage-types/force.md) with the [Ne'er Misser](../../equipment/weapons/neer-misser.md) or [Psychic](../../core-rules/damage-types/psychic.md) with a [Shadow Blade](../../spells/level-2/shadow-blade.md). The main-hand weapon's damage type is used even if the triggering attack was made with an off-hand weapon.
- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.
