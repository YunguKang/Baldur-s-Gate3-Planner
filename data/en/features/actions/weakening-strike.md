---
id: weakening-strike
title_en: Weakening Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Weakening_Strike
source_revision: 374483
source_lastmod: '2026-11-28T13:23:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Strength saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
uids:
- Target_HinderingSmash
properties:
  Cost: Action
  'Damage: 1~4 + modifiers': 1d4 + Strength or Dexterity modifier Weapon (Non-lethal)
  Details:
  - Melee Weapon Attack Roll
  - STR Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Weakening Strike

**Weakening Strike** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](../../core-rules/proficiency.md) in and wielding a [flail](../../equipment/other/flails.md), [rapier](../../equipment/other/rapiers.md), [warhammer](../../equipment/other/warhammers.md), or [war pick](../../equipment/other/war-picks.md) in their main hand.

## Description

Target an enemy's hands with a non-lethal attack and possibly inflict [Weak Grip](../../conditions/weak-grip.md).

Creatures without weapons can't have Weak Grip.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Weapon](../../equipment/weapons/weapons.md) (Non-lethal)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_HinderingSmash`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Weak Grip

**[Weak Grip](../../conditions/weak-grip.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Strength](../../core-rules/abilities/strength.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed if an ally [Helps](help.md) this creature.

## How to learn

Granted by wielding the following weapon types with [proficiency](../../core-rules/proficiency.md):

- [Flails](../../equipment/other/flails.md)
- [Rapiers](../../equipment/other/rapiers.md)
- [Warhammers](../../equipment/other/warhammers.md)
- [War Picks](../../equipment/other/war-picks.md)
