---
id: heartstopper
title_en: Heartstopper
section: features/actions
source_url: https://bg3.wiki/wiki/Heartstopper
source_revision: 385459
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Piercing damage
uids:
- Target_HeartStopper
properties:
  Cost: Action
  'Damage: 1~4 + modifiers': 1d4 + Strength or Dexterity modifier Piercing
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Heartstopper

Smash an enemy's chest in and possibly inflict [Chest Trauma](../../conditions/chest-trauma.md).

## Description

Smash an enemy's chest in and possibly inflict [Chest Trauma](../../conditions/chest-trauma.md).

[Undead](../../races/undead.md) and [constructs](https://bg3.wiki/wiki/Constructs) can't get Chest Trauma.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_HeartStopper`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Chest Trauma

**[Chest Trauma](../../conditions/chest-trauma.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Has [Disadvantage](../../core-rules/advantage.md) on Constitution [Saving Throws](../../core-rules/saving-throws.md) and has one fewer action.
- Removed by healing.

## How to learn

Granted by wielding the following weapon types with [proficiency](../../core-rules/proficiency.md):

- [Morningstars](../../equipment/other/morningstars.md)

## Notes

- The Chest Trauma condition caused by Heartstopper subtracts one Action from the affected creature. Chest Trauma does not affect Bonus actions nor Reactions.
