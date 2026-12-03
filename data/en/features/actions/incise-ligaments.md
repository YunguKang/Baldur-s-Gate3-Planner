---
id: incise-ligaments
title_en: Incise Ligaments
section: features/actions
source_url: https://bg3.wiki/wiki/Incise_Ligaments
source_revision: 438226
source_lastmod: '2026-11-28T13:28:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Slashing damage
- Sources of Necrotic damage
uids:
- Target_MAG_WeaponAction_Bonesaw
properties:
  Cost: Action
  'Damage: 1~6 + modifiers': Normal weapon damage + Proficiency bonus Slashing + 1d6 Necrotic
  Details:
  - Melee Weapon Attack Roll
  - DEX Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Incise Ligaments

**Incise Ligaments** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Bonesaw (+1)](../../equipment/weapons/bonesaw-plus-1.md) that deals additional [Necrotic](../../core-rules/damage-types/necrotic.md) damage, and possibly [slows](../../conditions/slowed.md) on the target. It cannot be used by player characters, even with the weapon equipped.

## Description

Grind your saw's blackest teeth into an enemy's calves and possibly [Slow](../../conditions/slowed.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~6 + modifiers**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_Bonesaw`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Slowed

**[Slowed](../../conditions/slowed.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Affected entity's [Movement Speed](../../core-rules/resources.md) is halved, and its [Armour Class](../../core-rules/armour-class.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) are reduced by 2.
- The entity can't take [Reactions](../../core-rules/resources.md)*[[See Notes](../../conditions/slowed.md)]* or make more than 1 attack per turn,*[[See: Bugs](../../conditions/slowed.md)]* and can only take either an [Action](../../core-rules/resources.md) or a [Bonus Action](../../core-rules/resources.md).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](../../conditions/slowed.md)]*

## How to learn

Granted by items:

- [Bonesaw (+1)](../../equipment/weapons/bonesaw-plus-1.md)
