---
id: sludgy-sling
title_en: Sludgy Sling
section: features/actions
source_url: https://bg3.wiki/wiki/Sludgy_Sling
source_revision: 423312
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Bludgeoning damage
uids:
- Shout_MudSlap_Myrmidon_Earth
- Shout_MudSlap_Wildshape_Myrmidon_Earth
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Bludgeoning
  Details:
  - DEX Save (DC 13)
  - 'Range: Self'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Targets: All other creatures in the radius'
  - 'Creates Area: Mud'
---

# Sludgy Sling

**Sludgy Sling** is an [Earth Myrmidon](../../creatures/earth-myrmidon.md) action. It sends out a a wave of mud that deals [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage to nearby creatures and mires the area in mud.

## Description

Overwhelm creatures with painfully heavy sludge, miring the area around yourself in thick mud.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)
  - Range: Self
  - AoE: 3 m (10 ft) Radius
  - Targets: All other creatures in the radius
  - Creates Area: Mud

## Technical details

UIDs

`Shout_MudSlap_Myrmidon_Earth`

Version used by myridon NPCs and summons

`Shout_MudSlap_Wildshape_Myrmidon_Earth`

Version used in wild shape form which deals magic damage

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md)

## Area: Mud

**[Mud](../../core-rules/surfaces/mud.md)**Duration: 3 turnsAoE: 3 m (10 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved. Type: [Surface](../../core-rules/areas.md) Condition: Difficult Terrain: Mud **[Difficult Terrain: Mud](../../conditions/difficult-terrain-mud.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Used by creatures: [Earth Myrmidon](../../creatures/earth-myrmidon.md) and [Wild Shape: Earth Myrmidon](wild-shape-earth-myrmidon.md)

## Notes

- The [Difficulty Class](../../core-rules/dice-rolls.md) of this action is fixed to 13 and does not scale with a [Wild Shaped](wild-shape-earth-myrmidon.md) druid's Wisdom.
- The Earth Myrmidon's movement speed is also affected by the Difficult Terrain created by the Mud surface.
