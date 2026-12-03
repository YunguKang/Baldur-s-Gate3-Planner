---
id: greatsword-slash
title_en: Greatsword Slash
section: features/actions
source_url: https://bg3.wiki/wiki/Greatsword_Slash
source_revision: 288832
source_lastmod: '2026-11-28T13:27:49Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee spell attacks
- Bonus actions
- Sources of Force damage
- Bugs
uids:
- Target_MainHandAttack_SpiritualWeapon_Greatsword
properties:
  Cost: Bonus Action
  'Damage: 2~9 + modifiers': 1d8 + 1 + Spellcasting modifier Force
  Details:
  - Melee Spell Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Greatsword Slash

**Greatsword Slash** is a class action used by the [Spiritual Weapon: Greatsword](../../spells/level-2/spiritual-weapon-greatsword.md) creature.

## Description

Slice into a target with your holy blade.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~9 + modifiers**: 1d8 + 1 + [Spellcasting modifier](../../spells/spells.md) [Force](../../core-rules/damage-types/force.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## At higher levels

[Upcast](../../core-rules/upcasting.md): The damage of this attack increases by 1d8 [Force](../../core-rules/damage-types/force.md) damage for every 2 spell slot levels above 2 used to cast [Spiritual Weapon](../../spells/level-2/spiritual-weapon.md).

## Technical details

UID

`Target_MainHandAttack_SpiritualWeapon_Greatsword`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Spiritual Weapon (greatsword)](../../creatures/spiritual-weapon-greatsword.md)

## Notes

- This attack uses the summoner's spellcasting modifier and proficiency bonus for the attack roll.

## Bugs

- The in-game tooltip is incorrect - all the damage dealt is [Force](../../core-rules/damage-types/force.md) damage.
