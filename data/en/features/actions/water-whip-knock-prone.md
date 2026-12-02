---
id: water-whip-knock-prone
title_en: 'Water Whip: Knock Prone'
section: features/actions
source_url: https://bg3.wiki/wiki/Water_Whip:_Knock_Prone
source_revision: 449401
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
uids:
- Target_WaterWhip_Prone
properties:
  Cost: Action + 2 Ki Points
  'Damage: 3~30': 3d10 Bludgeoning
  Details:
  - DEX Save (Weapon action DC)
  - 'Range: 9 m (30 ft)'
---

# Water Whip: Knock Prone

**Water Whip: Knock Prone** is a class action that allows a [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) monk to deal damage and knock a target prone.

## Description

Use the water whip to knock the target [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + 2 [Ki Points](https://bg3.wiki/wiki/Ki_Point)
- **Damage: 3~30**: 3d10 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))
  - Range: 9 m (30 ft)

## At higher levels

At level 9 with [Improved Elemental Casting](https://bg3.wiki/wiki/Improved_Elemental_Casting), the damage increases to 4d10 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning).

## Technical details

UID

`Target_WaterWhip_Prone`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## Condition: Martial Arts: Unarmed Strike

**[Martial Arts: Unarmed Strike](https://bg3.wiki/wiki/Martial_Arts:_Unarmed_Strike)**

Duration: 1 turn

- You can make an unarmed attack as a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) this turn.

## How to learn

This spell is a variation of:<br>[Water Whip](https://bg3.wiki/wiki/Water_Whip)

## Notes

- This spell and [Trip Attack (Ranged)](https://bg3.wiki/wiki/Trip_Attack_(Ranged)) are the only two sources of an indefinite prone effect. While an enemy can spend movement speed to end the [Prone](https://bg3.wiki/wiki/Prone) condition and get up, if it is prevented from moving (e.g. with [Ensnared](https://bg3.wiki/wiki/Ensnared), [Enwebbed](https://bg3.wiki/wiki/Enwebbed), or [Frightened](https://bg3.wiki/wiki/Frightened)), it will remain prone indefinitely.
- Along with [Fangs of the Fire Snake](https://bg3.wiki/wiki/Fangs_of_the_Fire_Snake) (which uses an unarmed attack roll), this is the only other Way of Four Elements abilities that scales with Strength or Dexterity rather than Wisdom.
- Since this uses weapon action DC, [Heightened Manoeuvre](https://bg3.wiki/wiki/Heightened_Manoeuvre) from the [Gauntlets of the Warmaster](https://bg3.wiki/wiki/Gauntlets_of_the_Warmaster) will apply. Conversely, bonuses to spell save DC such as [Lay Bare Their Weakness](https://bg3.wiki/wiki/Lay_Bare_Their_Weakness) from the [Hat of Uninhibited Kushigo](https://bg3.wiki/wiki/Hat_of_Uninhibited_Kushigo) *will not* apply.

## Bugs

- The combat log will incorrectly show the DC calculation as the base DC + Wisdom modifier + proficiency bonus, but the resulting DC will still be based on the higher of the character's Dexterity or Strength modifier.
