---
id: poison-mist
title_en: Poison Mist
section: features/actions
source_url: https://bg3.wiki/wiki/Poison_Mist
source_revision: 393063
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Poison damage
uids:
- Target_MAG_WeaponAction_PoisonMist
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Poison
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Creates Area: Poison Cloud'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Poison Mist

**Poison Mist** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Argument Solver](https://bg3.wiki/wiki/Argument_Solver).

## Description

On a hit, deal extra [Poison](https://bg3.wiki/wiki/Poison) damage equal to your [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) and surround the target in a [noxious cloud](https://bg3.wiki/wiki/Poison_Cloud) that possibly [Poisons](https://bg3.wiki/wiki/Poisoned) those within it.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: Normal weapon damage+ [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Poison](https://bg3.wiki/wiki/Poison)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: Normal weapon range
  - Creates Area: Poison Cloud
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_PoisonMist`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Area: Poison Cloud

**[Poison Cloud](https://bg3.wiki/wiki/Poison_Cloud)**Duration: 3 turnsAoE: 1.5 m (5 ft) Radius Chance to set Poisoned. Type: [Cloud](https://bg3.wiki/wiki/Area#Cloud) Condition: Poisoned **[Poisoned](https://bg3.wiki/wiki/Poisoned)**Duration: 1 turn[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) • Suffers [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Ability Checks](https://bg3.wiki/wiki/Checks).

## How to learn

Granted by items:

- [Argument Solver](https://bg3.wiki/wiki/Argument_Solver)

## Notes

- Targets inside the [Poison Cloud](https://bg3.wiki/wiki/Poison_Cloud) created by Poison Mist roll their saving throws against your [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) rather than your [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC).
- This action is actually an AoE attack. After striking the main target, an additional attack is made against *every* creature and object within the 1.5 m (5 ft) cloud radius around that target, including allies. Additional poison clouds are then spawned for each creature and object struck this way.
