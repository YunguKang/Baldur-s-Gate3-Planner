---
id: minor-conjuration-create-water
title_en: 'Minor Conjuration: Create Water'
section: features/actions
source_url: https://bg3.wiki/wiki/Minor_Conjuration:_Create_Water
source_revision: 420996
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Target_CreateWater_MinorConjuration
properties:
  Cost: Action
  Details:
  - 'Range: 9 m (30 ft)'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Creates Area: Water'
  - 'Recharge: Short rest'
---

# Minor Conjuration: Create Water

This spell is a special class version of [Create or Destroy Water](../../spells/level-1/create-or-destroy-water.md) that also allows the [Conjuration School](../../classes/subclasses/conjuration-school.md) wizard to conjure an area of water once per short rest. This action is equivalent to the level 1 version, but does not consume spell slots and cannot be upcasted.

## Description

Call forth rain. It extinguishes exposed flames and forms a [Water](../../core-rules/surfaces/water-surface.md) surface.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 9 m (30 ft)
  - AoE: 4 m (13 ft) Radius
  - Creates Area: Water
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Target_CreateWater_MinorConjuration`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Wet

**[Wet](../../conditions/wet.md)**

Duration: 3 turns

- [Immune](../../core-rules/resistances.md) to [Burning](../../conditions/burning.md) and [Wild Magic: Burning](../../conditions/wild-magic-burning-condition.md).
- [Resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.
- [Vulnerable](../../core-rules/resistances.md) to [Lightning](../../core-rules/damage-types/lightning.md) and [Cold](../../core-rules/damage-types/cold.md) damage.

## Area: Water

**[Water](../../core-rules/surfaces/water-surface.md)**AoE: 2 m (7 ft) Radius Douses unprotected flames. Can be electrified or frozen. Type: [Surface](../../core-rules/areas.md)

## How to learn

Classes:

- Class level 2: [Conjuration School](../../classes/subclasses/conjuration-school.md)
