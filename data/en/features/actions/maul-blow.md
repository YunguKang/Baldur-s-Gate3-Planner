---
id: maul-blow
title_en: Maul Blow
section: features/actions
source_url: https://bg3.wiki/wiki/Maul_Blow
source_revision: 292526
source_lastmod: '2026-11-28T13:27:49Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Sources of Force damage
- Bugs
uids:
- Target_MainHandAttack_SpiritualWeapon_Maul
properties:
  Cost: Bonus Action
  'Damage: 2~9 + modifiers': 1d8 + 1 + Spellcasting modifier Force
  Details: 'Melee: 1.5 m (5 ft)'
---

# Maul Blow

**Maul Blow** is the basic attack used by a summoned [Spiritual Weapon: Maul](../../spells/level-2/spiritual-weapon-maul.md).

## Description

Smash into a target with your mighty head.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~9 + modifiers**: 1d8 + 1 + [Spellcasting modifier](../../spells/spells.md) [Force](../../core-rules/damage-types/force.md)
- **Details**: Melee: 1.5 m (5 ft)

## At higher levels

[Upcast](../../core-rules/upcasting.md): The damage of this attack increases by 1d8 [Force](../../core-rules/damage-types/force.md) damage for every 2 spell slot levels above 2 used to cast [Spiritual Weapon](../../spells/level-2/spiritual-weapon.md).

## Technical details

UID

`Target_MainHandAttack_SpiritualWeapon_Maul`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Spiritual Weapon (maul)](../../creatures/spiritual-weapon-maul.md)

## Notes

- This attack uses the summoner's spellcasting modifier and proficiency bonus for the attack roll.

## Bugs

- The in-game tooltip is incorrect - all the damage dealt is [Force](../../core-rules/damage-types/force.md) damage.
