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

**Incise Ligaments** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Bonesaw (+1)](https://bg3.wiki/wiki/Bonesaw_(%2B1)) that deals additional [Necrotic](https://bg3.wiki/wiki/Necrotic) damage, and possibly [slows](https://bg3.wiki/wiki/Slowed_(condition)) on the target. It cannot be used by player characters, even with the weapon equipped.

## Description

Grind your saw's blackest teeth into an enemy's calves and possibly [Slow](https://bg3.wiki/wiki/Slowed) them.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~6 + modifiers**: Normal weapon damage+ [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Slashing](https://bg3.wiki/wiki/Slashing)+ 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_Bonesaw`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Slowed

**[Slowed](https://bg3.wiki/wiki/Slowed)**

Duration: 2 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)

- Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.
- The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction)*[[See Notes](https://bg3.wiki/wiki/Slowed#Notes)]* or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]*

## How to learn

Granted by items:

- [Bonesaw (+1)](https://bg3.wiki/wiki/Bonesaw_(%2B1))
