---
id: grand-slam
title_en: Grand Slam
section: features/actions
source_url: https://bg3.wiki/wiki/Grand_Slam
source_revision: 414020
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions which use weapon action DC
- Actions
- Sources of Thunder damage
- Bugs
- Actions that push or pull
uids:
- Target_MAG_WeaponAction_GrandSlam
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Thunder
  Details:
  - 'DEX Save (Weapon action DC + 2) (On Save: Targets still take half damage.)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Pushes: Shove distance (from AoE centre)'
  - 'Recharge: Short rest'
---

# Grand Slam

**Grand Slam** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to users of [Corpsegrinder](https://bg3.wiki/wiki/Corpsegrinder) that deals extra damage and potentially pushes them away.

## Description

Slam your weapon into the ground, dealing additional [Thunder](https://bg3.wiki/wiki/Thunder) damage equal to your [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus), thunderously impacting nearby foes and possibly pushing them away.

The target can't be pushed if it is Large or Huge in size.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: Normal weapon damage+ [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Thunder](https://bg3.wiki/wiki/Thunder)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2) (On Save: Targets still take half damage.)
  - AoE: 3 m (10 ft) Radius
  - Pushes: [Shove distance](https://bg3.wiki/wiki/Shove#Distance) (from AoE centre)
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UID

`Target_MAG_WeaponAction_GrandSlam`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## How to learn

Granted by items:

- [Corpsegrinder](https://bg3.wiki/wiki/Corpsegrinder)

## Notes

- This action does not count as an attack for the purposes of [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) and requires the wielder's full [Action](https://bg3.wiki/wiki/Resources#Action).

## Bugs

- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](https://bg3.wiki/wiki/Arcane_Synergy)
  - [Great Weapon Master: All In](https://bg3.wiki/wiki/Great_Weapon_Master:_All_In)
  - [Hunter's Mark](https://bg3.wiki/wiki/Hunter%27s_Mark)
  - [Wrath](https://bg3.wiki/wiki/Wrath)
- Despite the tooltip warning, [Large](https://bg3.wiki/wiki/Large) and bigger sized targets are pushed back.
- The combat log erroneously shows the formula for [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) in the saving throw, often showing a calculation that does not add up to the final DC. The actual value is calculated using [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC).
- Creatures knocked off ledges will not receive fall damage.
