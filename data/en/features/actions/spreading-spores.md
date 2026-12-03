---
id: spreading-spores
title_en: Spreading Spores
section: features/actions
source_url: https://bg3.wiki/wiki/Spreading_Spores
source_revision: 423517
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Bonus actions
- Sources of Necrotic damage
uids:
- Target_SpreadingSpores
properties:
  Cost: Bonus Action
  'Damage: 2~16': 2d8 Necrotic
  Details:
  - CON Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Targets: Non-ally creatures in the cloud'
  - 'Creates Area: Spreading Spores'
---

# Spreading Spores

**Spreading Spores** is a [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) druid class action unlocked at level 10. With [Symbiotic Entity](symbiotic-entity.md) active, these druids can create lingering clouds of spores that deal necrotic damage to any creatures within.

## Description

Seed an area in deadly spores that deal 2d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage per turn to all creatures that inhale them, except you and your allies.

The spores disappear when [Symbiotic Entity](symbiotic-entity.md) ends.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~16**: 2d8 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 9 m (30 ft)
  - AoE: 3 m (10 ft) Radius
  - Targets: Non-ally creatures in the cloud
  - Creates Area: Spreading Spores

## Technical details

UID

`Target_SpreadingSpores`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [Temporary](../../spells/technical/temporary-spell-flag.md)

## Area: Spreading Spores

**[Spreading Spores](../../spells/areas/spreading-spores-area.md)**Duration: 10 turnsAoE: 3 m (10 ft) Radius Beautiful as suspended snow, these spores sting your cheeks, set fire to your trachea, and putrefy your lungs. Type: [Summoned](../../core-rules/areas.md) Condition: Spreading Spores **[Spreading Spores](../../conditions/spreading-spores-condition.md)**[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Affected entity is inhaling dry, throat-closing spores that deal 2d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage per turn.

## How to learn

Classes:

- Class level 10: [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md)

## Notes

- Similar to [Cloudkill](../../spells/level-5/cloudkill.md), the initial use applies the condition dealing 2d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage, and the enemy takes 2d8 [Necrotic](../../core-rules/damage-types/necrotic.md) at the beginning of their turn.
- The Spreading Spore area is not treated as as a regular cloud layer, and stacks with other clouds such as [Cloudkill](../../spells/level-5/cloudkill.md) or [Darkness](../../spells/level-2/darkness.md).
- Spreading Spore works neither with [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), nor with [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md), except on a successful save due to a buggy interaction, and [Gloves of Battlemage's Power](../../equipment/handwear/gloves-of-battlemages-power.md). This is unlike [Cloudkill](../../spells/level-5/cloudkill.md) or [Wall of Fire](../../spells/level-4/wall-of-fire.md), which both have a bug that allows them to proc Arcane Synergy and Arcane Acuity.
