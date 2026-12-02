---
id: dawnburst-strike
title_en: Dawnburst Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Dawnburst_Strike
source_revision: 394891
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Radiant damage
- Bugs
uids:
- Target_MAG_WeaponAction_FlashingDawn
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Radiant
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Dawnburst Strike

**Dawnburst Strike** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [The Sacred Star](https://bg3.wiki/wiki/The_Sacred_Star).

## Description

Deal additional [Radiant](https://bg3.wiki/wiki/Radiant) damage equal to your [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus). On a hit, light erupts around you in a 3 m (10 ft) area. Enemies in the light must succeed a [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or be [Blinded](https://bg3.wiki/wiki/Blinded).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: Normal weapon damage+ [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Radiant](https://bg3.wiki/wiki/Radiant)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)
  - Range: Normal weapon range
  - AoE: 3 m (10 ft) Radius
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_FlashingDawn`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Blinded

**[Blinded](https://bg3.wiki/wiki/Blinded)**

Duration: 3 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](https://bg3.wiki/wiki/Advantage).

## How to learn

Granted by items:

- [The Sacred Star](https://bg3.wiki/wiki/The_Sacred_Star)

## Bugs

- The description in-game notes an incorrect [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 13 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) save. It requires a weapon action save with a +2 DC bonus.
- Despite the in-game description stating only enemies in the light must save against becoming blinded, the blindness affects all creatures in the area, even allies.
  - Due to a coding error, blindness does not affect the original target of the attack.
- The additional [Radiant](https://bg3.wiki/wiki/Radiant) damage is treated as a separate [damage rider source](https://bg3.wiki/wiki/DRS) even in [Honour Mode](https://bg3.wiki/wiki/Honour_Mode).
