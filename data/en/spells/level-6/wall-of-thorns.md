---
id: wall-of-thorns
title_en: Wall of Thorns
section: spells/level-6
source_url: https://bg3.wiki/wiki/Wall_of_Thorns
source_revision: 382730
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Conjuration spells
- Dexterity saving throws
- Actions
- Sources of Piercing damage
- Bugs
uids:
- Wall_WallOfThorns
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 7~56': 7d8 Piercing
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Wall of Thorns'
  - Concentration
---

# Wall of Thorns

**Wall of Thorns** is a [level 6 conjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to conjure a wall of brambles, Entangling and damaging any creatures who are in the area, or trying to pass through.

## Description

Create a wall of pliable, twisting thorns surrounded by [Entangling](https://bg3.wiki/wiki/Entangled) vines.

Creatures can move through the wall, but take 7d8 [Piercing](https://bg3.wiki/wiki/Piercing) damage per turn, their [Movement Speed](https://bg3.wiki/wiki/Movement_Speed) is quartered.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 6 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 7~56**: 7d8 [Piercing](https://bg3.wiki/wiki/Piercing)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - Creates Area: Wall of Thorns
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Wall_WallOfThorns`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Wall of Thorns

**[Wall of Thorns](https://bg3.wiki/wiki/Wall_of_Thorns_(area))**Duration: 60 turns Giant, twisted thorns have sprouted from the ground. They deal 7d8 [Piercing](https://bg3.wiki/wiki/Piercing) per turn, and quarter the [movement speed](https://bg3.wiki/wiki/Movement_speed) of all creatures walking through it. Type: [Summoned](https://bg3.wiki/wiki/Area#Summoned) Condition: Wall of Thorns **[Wall of Thorns](https://bg3.wiki/wiki/Wall_of_Thorns_(condition))**[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) • Walking through a wall of pliable, twisted thorns. • While within the wall, the affected entity's [movement speed](https://bg3.wiki/wiki/Movement_Speed) is quartered, and it takes 7d8 [Piercing](https://bg3.wiki/wiki/Piercing) damage per turn. Condition: Difficult Terrain **[Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain)** • [Movement Speed](https://bg3.wiki/wiki/Movement_Speed) halved

## How to learn

Classes:

- Class level 11: [Druid](https://bg3.wiki/wiki/Druid)

Used by creatures: [Harvard Willoughby (Nature's Vengeance)](https://bg3.wiki/wiki/Harvard_Willoughby_(Nature%27s_Vengeance))

## Notes

- This spell creates a wall from the first targeted point to the second targeted point, a distance of up to 36 m (120 ft). The wall is 4 m (13 ft) wide.

## Bugs

- The in-game tooltip says the duration is 1 turn, but this is incorrect: it can last until [Long Rest](https://bg3.wiki/wiki/Long_Rest).
- Spell save DC for Wall of Thorns is fixed at 3, and Entangling vines is at 12.
- Movement speed is halved instead of quartered.
