---
id: trephination
title_en: Trephination
section: features/actions
source_url: https://bg3.wiki/wiki/Trephination
source_revision: 374365
source_lastmod: '2026-11-28T13:28:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Piercing damage
- Sources of Necrotic damage
uids:
- Target_MAG_WeaponAction_Trepan
properties:
  Cost: Action
  'Damage: 1~6 + modifiers': Normal weapon damage + Proficiency bonus Piercing + 1d6 Necrotic
  Details:
  - Melee Weapon Attack Roll
  - DEX Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Trephination

**Trephination** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Trepan (+1)](https://bg3.wiki/wiki/Trepan_(%2B1)) that deals additional [Necrotic](https://bg3.wiki/wiki/Necrotic) damage and possibly knocks the target prone. It cannot be used by player characters, even with the weapon equipped.

## Description

Make a burr hole into an enemy's skull and possibly knock them [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~6 + modifiers**: Normal weapon damage+ [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Piercing](https://bg3.wiki/wiki/Piercing)+ 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_Trepan`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Granted by items:

- [Trepan (+1)](https://bg3.wiki/wiki/Trepan_(%2B1))
