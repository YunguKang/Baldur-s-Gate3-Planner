---
id: maiming-strike
title_en: Maiming Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Maiming_Strike
source_revision: 373912
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
uids:
- Target_CripplingStrike
properties:
  Cost: Action
  'Damage: 1~4 + modifiers': 1d4 + Strength or Dexterity modifier Weapon
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Maiming Strike

**Maiming Strike** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](../../core-rules/proficiency.md) in and wielding a [battleaxe](../../equipment/other/battleaxes.md) or [war pick](../../equipment/other/war-picks.md) in their main hand.

## Description

Possibly [Maims](../../conditions/maimed.md) your target. They can't move.

Flying creatures can't be Maimed.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Weapon](../../equipment/weapons/weapons.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Melee: 1.5 m (5 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_CripplingStrike`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Maimed

**[Maimed](../../conditions/maimed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- The affected creature's [Movement Speed](../../core-rules/resources.md) is reduced to 0.
- The affected creature has [Disadvantage](../../core-rules/advantage.md) on Dexterity [Saving Throws](../../core-rules/saving-throws.md).
- The condition is removed by healing.

## How to learn

Granted by items:

- [Shar's Spear of Evening](../../equipment/weapons/shars-spear-of-evening.md)
- [Selûne's Spear of Night](../../equipment/weapons/selunes-spear-of-night.md)
- [Nyrulna](../../equipment/weapons/nyrulna.md)

Granted by wielding the following weapon types with [proficiency](../../core-rules/proficiency.md):

- [Battleaxes](../../equipment/other/battleaxes.md)
- [War Picks](../../equipment/other/war-picks.md)

## Notes

- While this weapon action is normally only available on battleaxes and war picks, it is also granted by several unique weapons of other types.
