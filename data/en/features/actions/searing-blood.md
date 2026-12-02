---
id: searing-blood
title_en: Searing Blood
section: features/actions
source_url: https://bg3.wiki/wiki/Searing_Blood
source_revision: 373545
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Fire damage
- Sources of Piercing damage
- Bugs
uids:
- Target_MAG_WeaponAction_SearingBlood
properties:
  Cost: Action
  'Damage: 2~12 + modifiers': Normal weapon damage + Proficiency bonus Fire + 1d6 Fire + 1d6 Piercing (To self)
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Searing Blood

**Searing Blood** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Rupturing Blade](https://bg3.wiki/wiki/Rupturing_Blade).

## Description

Cut into an enemy, dealing an extra Proficiency bonus [Fire](https://bg3.wiki/wiki/Fire) and 1d6 [Fire](https://bg3.wiki/wiki/Fire) damage to them, while you yourself take 1d6 [Slashing](https://bg3.wiki/wiki/Slashing) damage. Additionally, the attack might cause the target to [Bleed](https://bg3.wiki/wiki/Bleeding) and [Burn](https://bg3.wiki/wiki/Burning).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~12 + modifiers**: Normal weapon damage+ [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Fire](https://bg3.wiki/wiki/Fire)+ 1d6 [Fire](https://bg3.wiki/wiki/Fire)+ 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) (To self)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)
  - Melee: 1.5 m (5 ft)
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_SearingBlood`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Bleeding

**[Bleeding](https://bg3.wiki/wiki/Bleeding)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)

- Takes 2 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage at the start of each turn and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by healing.

## Condition: Burning

**[Burning](https://bg3.wiki/wiki/Burning)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)

- Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## How to learn

Granted by items:

- [Rupturing Blade](https://bg3.wiki/wiki/Rupturing_Blade)

## Notes

- The target makes separate saving throws to avoid [Bleeding](https://bg3.wiki/wiki/Bleeding) and [Burning](https://bg3.wiki/wiki/Burning).
- This attack's damage modifiers function as [damage rider sources](https://bg3.wiki/wiki/Damage_rider_source), even in [Honour mode](https://bg3.wiki/wiki/Honour_mode). Consequently, riders such as [Phalar Aluve: Shriek](https://bg3.wiki/wiki/Phalar_Aluve:_Shriek) and [Hex](https://bg3.wiki/wiki/Hex) trigger separately for the weapon's base damage, the 1d6 fire damage, and the proficiency bonus fire damage. Notably, these bonuses also apply to the 1d6 slashing damage reflected back onto the attacker.

## Bugs

- The tooltip makes no mention of applying Bleeding and Burning.
