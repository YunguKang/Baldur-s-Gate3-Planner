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

This spell is a special class version of [Create or Destroy Water](https://bg3.wiki/wiki/Create_or_Destroy_Water) that also allows the [Conjuration School](https://bg3.wiki/wiki/Conjuration_School) wizard to conjure an area of water once per short rest. This action is equivalent to the level 1 version, but does not consume spell slots and cannot be upcasted.

## Description

Call forth rain. It extinguishes exposed flames and forms a [Water](https://bg3.wiki/wiki/Water_(surface)) surface.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - Range: 9 m (30 ft)
  - AoE: 4 m (13 ft) Radius
  - Creates Area: Water
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UID

`Target_CreateWater_MinorConjuration`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Wet

**[Wet](https://bg3.wiki/wiki/Wet)**

Duration: 3 turns

- [Immune](https://bg3.wiki/wiki/Immune) to [Burning](https://bg3.wiki/wiki/Burning) and [Wild Magic: Burning](https://bg3.wiki/wiki/Wild_Magic:_Burning_(condition)).
- [Resistant](https://bg3.wiki/wiki/Resistant) to [Fire](https://bg3.wiki/wiki/Fire) damage.
- [Vulnerable](https://bg3.wiki/wiki/Vulnerable) to [Lightning](https://bg3.wiki/wiki/Lightning) and [Cold](https://bg3.wiki/wiki/Cold) damage.

## Area: Water

**[Water](https://bg3.wiki/wiki/Water_(surface))**AoE: 2 m (7 ft) Radius Douses unprotected flames. Can be electrified or frozen. Type: [Surface](https://bg3.wiki/wiki/Area#Surface)

## How to learn

Classes:

- Class level 2: [Conjuration School](https://bg3.wiki/wiki/Conjuration_School)
