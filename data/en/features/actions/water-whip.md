---
id: water-whip
title_en: Water Whip
section: features/actions
source_url: https://bg3.wiki/wiki/Water_Whip
source_revision: 424786
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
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
- Target_WaterWhip
- Target_WaterWhip_Umberlee
properties:
  Cost: Action + 2 Ki Points
  'Damage: 3~30': 3d10 Bludgeoning
  Details:
  - 'DEX Save (Weapon action DC) (On Save: Target still takes half damage but no other effects)'
  - 'Range: 9 m (30 ft)'
---

# Water Whip

**Water Whip** is an action that allows a [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) monk to either knock a target prone, or pull it closer.

## Description

Possibly pulls a target 9 m (30 ft) toward you or knocks it [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + 2 [Ki Points](https://bg3.wiki/wiki/Ki_Point)
- **Damage: 3~30**: 3d10 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC)) (On Save: Target still takes half damage but no other effects)
  - Range: 9 m (30 ft)

## At higher levels

At level 9 with [Improved Elemental Casting](https://bg3.wiki/wiki/Improved_Elemental_Casting), the damage increases to 4d10 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning).

## Technical details

UIDs

`Target_WaterWhip`

The normal version accessible through Way of the Four Elements

`Target_WaterWhip_Umberlee`

Version used by Allandra Grey that does not used Ki points or grant a bonus unarmed strike

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag))

## Variants

- [Water Whip: Knock Prone](https://bg3.wiki/wiki/Water_Whip:_Knock_Prone)
- [Water Whip: Pull](https://bg3.wiki/wiki/Water_Whip:_Pull)

## Grants:

- [Martial Arts: Bonus Unarmed Strike](https://bg3.wiki/wiki/Martial_Arts:_Bonus_Unarmed_Strike)

## How to learn

Classes:

- Class level 3: [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements)

## Notes

- Along with [Fangs of the Fire Snake](https://bg3.wiki/wiki/Fangs_of_the_Fire_Snake) (which uses an unarmed attack roll), this is the only other Way of Four Elements abilities that scales with Strength or Dexterity rather than Wisdom.
- Since this uses weapon action DC, [Heightened Manoeuvre](https://bg3.wiki/wiki/Heightened_Manoeuvre) from the [Gauntlets of the Warmaster](https://bg3.wiki/wiki/Gauntlets_of_the_Warmaster) will apply. Conversely, bonuses to spell save DC such as [Lay Bare Their Weakness](https://bg3.wiki/wiki/Lay_Bare_Their_Weakness) from the [Hat of Uninhibited Kushigo](https://bg3.wiki/wiki/Hat_of_Uninhibited_Kushigo) *will not* apply.

## Bugs

- The combat log will incorrectly show the DC calculation as the base DC + Wisdom modifier + proficiency bonus, but the resulting DC will still be based on the higher of the character's Dexterity or Strength modifier.
