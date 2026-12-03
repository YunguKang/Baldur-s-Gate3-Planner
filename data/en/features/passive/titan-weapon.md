---
id: titan-weapon
title_en: Titan Weapon
section: features/passive
source_url: https://bg3.wiki/wiki/Titan_Weapon
source_revision: 446619
source_lastmod: '2026-11-28T13:24:00Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_StrengthBonusToWeaponDamage_Passive
---

# Titan Weapon

**Titan Weapon** is a passive feature that adds your Strength modifier to your ranged weapon attacks.

## Description

This weapon deals additional damage equal to your [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md).

The weapon only adds the modifier if it improves your chance to hit.

## Technical details

UID

`MAG_StrengthBonusToWeaponDamage_Passive`

## How to learn

Granted by the weapons:

- [Titanstring Bow](../../equipment/weapons/titanstring-bow.md)

## Notes

- Titan Weapon adds a minimum of +1 to the damage roll, even if the attacker has a [Strength](../../core-rules/abilities/strength.md) of 11 or lower.
  - The bonus damage is in addition to the normal [Dexterity](../../core-rules/abilities/dexterity.md) bonus for ranged weapons.
  - The bonus damage can be applied [multiple times](../../core-rules/damage-mechanics.md) to a single ranged weapon attack. For example, special [arrows](../../items/consumables/arrows.md) with additional damage will receive the bonus to its additional damage, e.g. the additional Necrotic damage from [Arrow of Ilmater](../../items/consumables/arrow-of-ilmater.md) will also receive bonus Necrotic damage equal to your Strength modifier. Another example is a rogue's [Sneak Attack](../../disambiguation/sneak-attack-disambiguation.md) when used as a reaction.
    - This is mostly changed in [Honour mode](../../core-rules/difficulty.md), but the bonus damage can still apply to special arrows.
- The bonus damage applies to most [Arcane Shots](../other/arcane-shots.md). Notably, [Arcane Shot: Seeking Arrow](../actions/arcane-shot-seeking-arrow.md) and [Arcane Shot: Piercing Arrow](../actions/arcane-shot-piercing-arrow.md) do not apply the bonus damage due to the lack of attack rolls for these actions.

## Bugs

- Titan Weapon has an extra description that states "The weapon only adds the modifier if it improves your chance to hit." but this has no actual function/relevance.
- The bonus damage from Strength is not reflected on the character sheet or *Ranged Attack* tooltip.
