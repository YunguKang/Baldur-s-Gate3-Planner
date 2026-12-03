---
id: raging-vortex
title_en: Raging Vortex
section: features/actions
source_url: https://bg3.wiki/wiki/Raging_Vortex
source_revision: 422115
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Sources of Bludgeoning damage
uids:
- Target_RagingVortex_Myrmidon_Air
properties:
  Cost: Action
  'Damage: 2~16': 2d8 Bludgeoning
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Raging Vortex'
  - 'Duration: 10 turns'
---

# Raging Vortex

**Raging Vortex** is an Air Myrmidon action that creates a swirling vortex that deals damage and silences any creature inside.

## Description

Spiral the wind into a choking maelstrom that inflicts 2d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage per turn and [Silences](../../conditions/silenced.md) creatures.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~16**: 2d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Range: 18 m (60 ft)
  - Creates Area: Raging Vortex
  - Duration: 10 turns

## Technical details

UID

`Target_RagingVortex_Myrmidon_Air`

Spell flags

[IsMelee](../../spells/technical/ismelee-spell-flag.md), Wildshape

## Area: Raging Vortex

**[Raging Vortex](../../spells/areas/raging-vortex-area.md)**Duration: 10 turnsAoE: 6 m (20 ft) Radius Creatures that remain in the aura are [Silenced](../../conditions/silenced.md) and take 2d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage per turn. Type: [Summoned](../../core-rules/areas.md) Condition: Raging Vortex Aura **[Raging Vortex Aura](../../conditions/raging-vortex-aura.md)** • Affected entity is [Silenced](../../conditions/silenced.md) and and takes 2d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage per turn while remaining in the vortex.

## How to learn

Used by creatures: [Air Myrmidon](../../creatures/air-myrmidon.md) and [Wild Shape: Air Myrmidon](wild-shape-air-myrmidon.md)

## Notes

- Each Air myrmidon can only have one Raging Vortex active at a time.
- This ability does not require concentration. As a side effect, this means the only way to cancel the effect early is to create a new Raging Vortex.
