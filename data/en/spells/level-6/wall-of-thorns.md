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

**Wall of Thorns** is a [level 6 conjuration spell](../spells.md). It allows spellcasters to conjure a wall of brambles, Entangling and damaging any creatures who are in the area, or trying to pass through.

## Description

Create a wall of pliable, twisting thorns surrounded by [Entangling](../../conditions/entangled.md) vines.

Creatures can move through the wall, but take 7d8 [Piercing](../../core-rules/damage-types/piercing.md) damage per turn, their [Movement Speed](../../core-rules/resources.md) is quartered.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Damage: 7~56**: 7d8 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - Creates Area: Wall of Thorns
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Wall_WallOfThorns`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Area: Wall of Thorns

**[Wall of Thorns](../areas/wall-of-thorns-area.md)**Duration: 60 turns Giant, twisted thorns have sprouted from the ground. They deal 7d8 [Piercing](../../core-rules/damage-types/piercing.md) per turn, and quarter the [movement speed](../../core-rules/resources.md) of all creatures walking through it. Type: [Summoned](../../core-rules/areas.md) Condition: Wall of Thorns **[Wall of Thorns](../../conditions/wall-of-thorns-condition.md)**[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Walking through a wall of pliable, twisted thorns. • While within the wall, the affected entity's [movement speed](../../core-rules/resources.md) is quartered, and it takes 7d8 [Piercing](../../core-rules/damage-types/piercing.md) damage per turn. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)** • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Classes:

- Class level 11: [Druid](../../classes/druid.md)

Used by creatures: [Harvard Willoughby (Nature's Vengeance)](../../creatures/harvard-willoughby-natures-vengeance.md)

## Notes

- This spell creates a wall from the first targeted point to the second targeted point, a distance of up to 36 m (120 ft). The wall is 4 m (13 ft) wide.

## Bugs

- The in-game tooltip says the duration is 1 turn, but this is incorrect: it can last until [Long Rest](../../core-rules/resting.md).
- Spell save DC for Wall of Thorns is fixed at 3, and Entangling vines is at 12.
- Movement speed is halved instead of quartered.
