---
id: zephyr-break
title_en: Zephyr Break
section: features/actions
source_url: https://bg3.wiki/wiki/Zephyr_Break
source_revision: 430865
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Strength saving throws
- Actions
- Sources of Thunder damage
- Bugs
- Actions that push or pull
uids:
- Zone_MAG_ZephyrBreak
properties:
  Cost: Action
  'Damage: 6~36': 6d6 Thunder
  Details:
  - 'STR Save (Spell save DC) (On Save: Targets still take half damage. [ See: Bugs ])'
  - 'Range: 12 m (40 ft)'
  - 'Pushes: 5 m (17 ft)'
  - 'Recharge: Short rest'
---

# Zephyr Break

**Zephyr Break** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by users of [Nyrulna](https://bg3.wiki/wiki/Nyrulna) that pushes enemies and deals weapon damage.

## Description

Zephyr Break imitates the effects of the spell [Gust of Wind](https://bg3.wiki/wiki/Gust_of_Wind) while dealing thunder damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 6~36**: 6d6 [Thunder](https://bg3.wiki/wiki/Thunder)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage.*[See: Bugs]*)
  - Range: 12 m (40 ft)
  - Pushes: 5 m (17 ft)
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UID

`Zone_MAG_ZephyrBreak`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), IsDefaultWeaponAction

## Condition: Off Balance

**[Off Balance](https://bg3.wiki/wiki/Off_Balance)**

Duration: 2 turns

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- The affected entity has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Ability Checks](https://bg3.wiki/wiki/Ability_Check), and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) against the entity have [Advantage](https://bg3.wiki/wiki/Advantage).
- Removed by taking damage or when [Helped](https://bg3.wiki/wiki/Help).

## How to learn

Granted by items:

- [Nyrulna](https://bg3.wiki/wiki/Nyrulna)

## Notes

- Despite Zephyr Break being listed as a "Level 2 Evocation Spell", this ability can be used while [Raging](https://bg3.wiki/wiki/Rage).

## Bugs

- Targets take 3d6 [Thunder](https://bg3.wiki/wiki/Thunder) damage on a successful saving throw.
