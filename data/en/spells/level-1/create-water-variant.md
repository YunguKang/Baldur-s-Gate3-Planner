---
id: create-water-variant
title_en: Create Water (variant)
section: spells/level-1
source_url: https://bg3.wiki/wiki/Create_Water_(variant)
source_revision: 410870
source_lastmod: '2026-11-28T13:28:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell pages without how-to-learn
- Spells
- Level 1 Spells
- Transmutation spells
- Actions
uids:
- Target_LOW_SorcerousSundries_MageHandCreateWater
properties:
  Cost: Action
  Details:
  - 'Range: 9 m (30 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Water'
---

# Create Water (variant)

**Create Water** is a [level 1 transmutation spell](../spells.md). This spell is a variant of [Create Water](create-water.md) that allows spellcasters to conjure an smaller, temporary area of water that rain from thin air and forms a water surface without expending a spell slot. Creatures standing in the area when the spell is cast will become [Wet](../../conditions/wet.md). It cannot be learned by party members.

## Description

Call forth rain. It extinguishes exposed flames and forms a [Water](../../core-rules/surfaces/water-surface.md) surface.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 9 m (30 ft)
  - AoE: 2 m (7 ft) Radius
  - Creates Area: Water

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_SorcerousSundries_MageHandCreateWater`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Wet

**[Wet](../../conditions/wet.md)**

Duration: 2 turns

- [Immune](../../core-rules/resistances.md) to [Burning](../../conditions/burning.md) and [Wild Magic: Burning](../../conditions/wild-magic-burning-condition.md).
- [Resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.
- [Vulnerable](../../core-rules/resistances.md) to [Lightning](../../core-rules/damage-types/lightning.md) and [Cold](../../core-rules/damage-types/cold.md) damage.

## Area: Water

**[Water](../../core-rules/surfaces/water-surface.md)**AoE: 4 m (13 ft) Radius Douses unprotected flames. Can be electrified or frozen. Type: [Surface](../../core-rules/areas.md)

## How to learn

*(Information not yet added.)*

## Notes

- Cast by a pair of [Mage Hands](../level-0/mage-hand.md) watering plants on the balcony of [Ramazith's Tower](../../locations/ramaziths-tower.md).
- Prior to Patch 6, this spell was available to [Druids](../../classes/druid.md), [Clerics](../../classes/cleric.md) and level 6 [Storm Sorcery](../../classes/subclasses/storm-sorcery.md) [Sorcerers](../../classes/sorcerer.md) if you had unlocked level 2 spell slots.[*verify*]
- This variant of [Create Water](create-water.md) creates a smaller area that only lasts 4 turns. It also inflicts [Wet](../../conditions/wet.md) for a shorter amount of time, but does not cost any spell slots.
