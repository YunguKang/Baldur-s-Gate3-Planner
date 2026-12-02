---
id: water-whip-pull
title_en: 'Water Whip: Pull'
section: features/actions
source_url: https://bg3.wiki/wiki/Water_Whip:_Pull
source_revision: 449402
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions which use weapon action DC
- Actions
- Ki actions
- Sources of Bludgeoning damage
- Bugs
- Actions that push or pull
uids:
- Target_WaterWhip_Pull
properties:
  Cost: Action + 2 Ki Points
  'Damage: 3~30': 3d10 Bludgeoning
  Details:
  - DEX Save (Weapon action DC)
  - 'Range: 9 m (30 ft)'
  - 'Pulls: 9 m (30 ft)'
---

# Water Whip: Pull

**Water Whip: Pull** is a class action that allows a [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) monk to deal damage and pull a target towards them.

## Description

Use the water whip to pull the target towards you.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + 2 [Ki Points](https://bg3.wiki/wiki/Ki_Point)
- **Damage: 3~30**: 3d10 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))
  - Range: 9 m (30 ft)
  - Pulls: 9 m (30 ft)

## At higher levels

At level 9 with [Improved Elemental Casting](https://bg3.wiki/wiki/Improved_Elemental_Casting), the damage increases to 4d10 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning).

## Technical details

UID

`Target_WaterWhip_Pull`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Martial Arts: Unarmed Strike

**[Martial Arts: Unarmed Strike](https://bg3.wiki/wiki/Martial_Arts:_Unarmed_Strike)**

Duration: 1 turn

- You can make an unarmed attack as a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) this turn.

## How to learn

This spell is a variation of:<br>[Water Whip](https://bg3.wiki/wiki/Water_Whip)

## Notes

- Along with [Fangs of the Fire Snake](https://bg3.wiki/wiki/Fangs_of_the_Fire_Snake) (which uses an unarmed attack roll), this is the only other Way of Four Elements abilities that scales with Strength or Dexterity rather than Wisdom.
- Since this uses weapon action DC, [Heightened Manoeuvre](https://bg3.wiki/wiki/Heightened_Manoeuvre) from the [Gauntlets of the Warmaster](https://bg3.wiki/wiki/Gauntlets_of_the_Warmaster) will apply. Conversely, bonuses to spell save DC such as [Lay Bare Their Weakness](https://bg3.wiki/wiki/Lay_Bare_Their_Weakness) from the [Hat of Uninhibited Kushigo](https://bg3.wiki/wiki/Hat_of_Uninhibited_Kushigo) *will not* apply.

## Bugs

- Pulling a target off of a ledge with this spell cannot cause fall damage since it is missing the [AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)) flag.
- The combat log will incorrectly show the DC calculation as the base DC + Wisdom modifier + proficiency bonus, but the resulting DC will still be based on the higher of the character's Dexterity or Strength modifier.
