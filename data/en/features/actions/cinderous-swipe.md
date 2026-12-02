---
id: cinderous-swipe
title_en: Cinderous Swipe
section: features/actions
source_url: https://bg3.wiki/wiki/Cinderous_Swipe
source_revision: 448430
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Bugs
uids:
- Zone_RangedSwipe_Myrmidon_Fire
- Zone_RangedSwipe_Wildshape_Myrmidon_Fire
properties:
  Cost: Action
  'Damage: 2~12': Normal weapon damage + 2d6 Fire
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'AoE: 5 m (17 ft) Cone'
---

# Cinderous Swipe

**Cinderous Swipe** is a [Fire Myrmidon](https://bg3.wiki/wiki/Fire_Myrmidon) action. You can use this ability to make a melee attack in a large cone shape and deal extra [Fire](https://bg3.wiki/wiki/Fire) damage.

## Description

Create a blooming cone of fire as you swipe at a foe.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage.)
  - AoE: 5 m (17 ft) Cone

## Technical details

UIDs

`Zone_RangedSwipe_Myrmidon_Fire`

Version used by summoned myrmidons

`Zone_RangedSwipe_Wildshape_Myrmidon_Fire`

Version used in wild shape form which does reduced damage

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), Wildshape

## How to learn

Used by creatures: [Fire Myrmidon](https://bg3.wiki/wiki/Fire_Myrmidon)

## Notes

- When used with [Conjure Elemental: Fire Myrmidon](https://bg3.wiki/wiki/Conjure_Elemental:_Fire_Myrmidon), the DC of this ability will be 11: 8 (Base DC) - 1 (Intelligence) + 4 (Proficiency). When used by a druid with [Wild Shape: Fire Myrmidon](https://bg3.wiki/wiki/Wild_Shape:_Fire_Myrmidon), the DC will be the druid's [spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC) which will likely be much higher.
- This action does not count as an attack for use with [Wild Strike](https://bg3.wiki/wiki/Wild_Strike) or [Improved Wild Strike](https://bg3.wiki/wiki/Improved_Wild_Strike).

## Bugs

- The version of this ability granted in wild shape form deals only 1d6 [Fire](https://bg3.wiki/wiki/Fire) extra damage, not 2d6 [Fire](https://bg3.wiki/wiki/Fire) like the tooltip says.
