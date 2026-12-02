---
id: soulbreaker
title_en: Soulbreaker
section: features/actions
source_url: https://bg3.wiki/wiki/Soulbreaker
source_revision: 402407
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Psychic damage
- Bugs
uids:
- Target_MAG_WeaponAction_Mindcrush
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Psychic
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Soulbreaker

**Soulbreaker** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Soulbreaker Greatsword](https://bg3.wiki/wiki/Soulbreaker_Greatsword) and [Silver Sword of the Astral Plane](https://bg3.wiki/wiki/Silver_Sword_of_the_Astral_Plane).

## Description

Rend the enemy's body and soul, dealing additional [Psychic](https://bg3.wiki/wiki/Psychic) damage equal to your [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus), and possibly [Stun](https://bg3.wiki/wiki/Stunned) them.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: Normal weapon damage+ [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Psychic](https://bg3.wiki/wiki/Psychic)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_Mindcrush`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Stunned

**[Stunned](https://bg3.wiki/wiki/Stunned)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)

- Affected creatures cannot move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- Affected creatures automatically fail [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement), [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration), [Unshackling Strike](https://bg3.wiki/wiki/Unshackling_Strike).
- Attack Rolls against affected creatures have [Advantage](https://bg3.wiki/wiki/Advantage).
- Breaks [Concentration](https://bg3.wiki/wiki/Concentration) of target when applied

## How to learn

Granted by items:

- [Soulbreaker Greatsword](https://bg3.wiki/wiki/Soulbreaker_Greatsword)
- [Silver Sword of the Astral Plane](https://bg3.wiki/wiki/Silver_Sword_of_the_Astral_Plane)

## Bugs

- The additional [Psychic](https://bg3.wiki/wiki/Psychic) damage is treated as a separate [damage rider source](https://bg3.wiki/wiki/DRS) even in [Honour Mode](https://bg3.wiki/wiki/Honour_Mode).
