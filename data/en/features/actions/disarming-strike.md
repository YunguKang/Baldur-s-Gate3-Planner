---
id: disarming-strike
title_en: Disarming Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Disarming_Strike
source_revision: 417737
source_lastmod: '2026-11-28T13:25:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Strength saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Piercing damage
uids:
- Target_DisarmingStrike
properties:
  Cost: Action
  'Damage: 1~4 + modifiers': 1d4 + Strength or Dexterity modifier Piercing
  Details:
  - Melee Weapon Attack Roll
  - STR Save (Weapon action DC)
  - 'Range: Normal weapon range'
  - 'Targets: Creature wielding a weapon'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Disarming Strike

> Not to be confused with [Disarming Attack](../passive/disarming-attack.md)

**Disarming Strike** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](../../core-rules/proficiency.md) in and wielding a [trident](../../equipment/other/tridents.md) in their main hand.

## Description

Focus your attack on your foe's hands and possibly force them to drop the weapons they are holding.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range
  - Targets: Creature wielding a weapon
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_DisarmingStrike`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Weapon Dropped!

**[Weapon Dropped!](https://bg3.wiki/wiki/Weapon_Dropped!)**

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- An enemy has made you drop your weapon to the ground.

## How to learn

Granted by wielding the following weapon types with [proficiency](../../core-rules/proficiency.md):

- [Tridents](../../equipment/other/tridents.md)

## Notes

- Target must have an actual weapon equipped; claws and the like do not count and cannot be dropped.
- A successful [Strength](../../core-rules/abilities/strength.md) [Saving Throw](../../core-rules/saving-throws.md) prevents the weapon from being dropped, but the damage still applies.
- This action is essentially a weaker variant of the [Disarming Attack (Melee)](https://bg3.wiki/wiki/Disarming_Attack_(Melee)) action available to [Battle Master](../../classes/subclasses/battle-master.md) fighters.
