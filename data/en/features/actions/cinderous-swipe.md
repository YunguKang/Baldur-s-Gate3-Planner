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

**Cinderous Swipe** is a [Fire Myrmidon](../../creatures/fire-myrmidon.md) action. You can use this ability to make a melee attack in a large cone shape and deal extra [Fire](../../core-rules/damage-types/fire.md) damage.

## Description

Create a blooming cone of fire as you swipe at a foe.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - AoE: 5 m (17 ft) Cone

## Technical details

UIDs

`Zone_RangedSwipe_Myrmidon_Fire`

Version used by summoned myrmidons

`Zone_RangedSwipe_Wildshape_Myrmidon_Fire`

Version used in wild shape form which does reduced damage

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), Wildshape

## How to learn

Used by creatures: [Fire Myrmidon](../../creatures/fire-myrmidon.md)

## Notes

- When used with [Conjure Elemental: Fire Myrmidon](../../spells/level-6/conjure-elemental-fire-myrmidon.md), the DC of this ability will be 11: 8 (Base DC) - 1 (Intelligence) + 4 (Proficiency). When used by a druid with [Wild Shape: Fire Myrmidon](wild-shape-fire-myrmidon.md), the DC will be the druid's [spell save DC](../../core-rules/dice-rolls.md) which will likely be much higher.
- This action does not count as an attack for use with [Wild Strike](../passive/wild-strike.md) or [Improved Wild Strike](../passive/improved-wild-strike.md).

## Bugs

- The version of this ability granted in wild shape form deals only 1d6 [Fire](../../core-rules/damage-types/fire.md) extra damage, not 2d6 [Fire](../../core-rules/damage-types/fire.md) like the tooltip says.
