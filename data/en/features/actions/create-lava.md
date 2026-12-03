---
id: create-lava
title_en: Create Lava
section: features/actions
source_url: https://bg3.wiki/wiki/Create_Lava
source_revision: 441174
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
uids:
- Shout_CreateLava
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'Creates Area: Lava'
---

# Create Lava

**Create Lava** is a bonus action available to [Lava Elementals](../../creatures/lava-elemental-creature.md) which turns the ground they are standing on into lava.

## Description

Draw on the Plane of Fire to melt the ground and create a small [Lava](../../core-rules/surfaces/lava.md) surface under you.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Creates Area: Lava

## Technical details

UID

`Shout_CreateLava`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Melt the Earth

**[Melt the Earth](../../conditions/melt-the-earth.md)**

Duration: 3 turns

- [Lava](../../core-rules/surfaces/lava.md) pools in this creature's footsteps.

## Area: Lava

**[Lava](../../core-rules/surfaces/lava.md)**Duration: 10 turnsAoE: 1.3 m (4 ft) Radius Deals 10d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Melting **[Melting](../../conditions/melting.md)**Duration: Whilst on surface • Takes 10d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Condition: Difficult Terrain: Lava **[Difficult Terrain: Lava](../../conditions/difficult-terrain-lava.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Used by creatures: [Lava Elemental](https://bg3.wiki/wiki/Lava_Elemental)
