---
id: spear-thrust
title_en: Spear Thrust
section: features/actions
source_url: https://bg3.wiki/wiki/Spear_Thrust
source_revision: 316663
source_lastmod: '2026-11-28T13:27:49Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Sources of Force damage
- Bugs
uids:
- Target_MainHandAttack_SpiritualWeapon_Spear
properties:
  Cost: Bonus Action
  'Damage: 2~9 + modifiers': 1d8 + 1 + Spellcasting modifier Force
  Details: 'Melee: 1.5 m (5 ft)'
---

# Spear Thrust

**Spear Thrust** is the basic attack used by a summoned [Spiritual Weapon: Spear](../../spells/level-2/spiritual-weapon-spear.md).

## Description

Skewer a target upon your holy spike.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~9 + modifiers**: 1d8 + 1 + [Spellcasting modifier](../../spells/spells.md) [Force](../../core-rules/damage-types/force.md)
- **Details**: Melee: 1.5 m (5 ft)

## At higher levels

[Upcast](../../core-rules/upcasting.md): The damage of this attack increases by 1d8 [Force](../../core-rules/damage-types/force.md) damage for every 2 spell slot levels above 2 used to cast [Spiritual Weapon](../../spells/level-2/spiritual-weapon.md).

## Technical details

UID

`Target_MainHandAttack_SpiritualWeapon_Spear`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Spiritual Weapon (spear)](../../creatures/spiritual-weapon-spear.md)

## Notes

- This attack uses the summoner's spellcasting modifier and proficiency bonus for the attack roll.

## Bugs

- The in-game tooltip is incorrect - all the damage dealt is [Force](../../core-rules/damage-types/force.md) damage.
