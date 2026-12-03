---
id: entangle-dryad
title_en: Entangle (Dryad)
section: spells/level-0
source_url: https://bg3.wiki/wiki/Entangle_(Dryad)
source_revision: 278884
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Strength saving throws
- Actions
uids:
- Target_Entangle_Dryad
properties:
  Cost: Action
  Details:
  - STR Save
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Twisting Vines'
  - Concentration
---

# Entangle (Dryad)

**Entangle** is a [cantrip](../spells.md). This spell allows spellcasters to conjure magical vines and turn an area within range into difficult terrain. Creatures are possibly [Entangled](../../conditions/entangled.md) and move at half speed while standing in this area.

## Description

Create a vine surface, slowing down creatures, possibly [Entangling](../../conditions/entangled.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Twisting Vines
  - [Concentration](../../core-rules/concentration.md)

## Technical details

UID

`Target_Entangle_Dryad`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Area: Twisting Vines

**[Twisting Vines](../../core-rules/surfaces/twisting-vines.md)**Duration: 10 turnsAoE: 3 m (10 ft) Radius Difficult terrain - movement speed is halved and creatures may become Entangled. Entangled creatures cannot move. Type: [Surface](../../core-rules/areas.md) Condition: Entangled **[Entangled](../../conditions/entangled.md)**Duration: 1 turn[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Cannot move.<br>• [Attack Rolls](../../core-rules/attacks.md) against the creature have [Advantage](../../core-rules/advantage.md), while the creature's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md). Condition: Difficult Terrain: Vines **[Difficult Terrain: Vines](../../conditions/difficult-terrain-vines.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Used by creatures: [Dryad](../../creatures/dryad.md)
