---
id: erupting-cinder
title_en: Erupting Cinder
section: features/actions
source_url: https://bg3.wiki/wiki/Erupting_Cinder
source_revision: 402554
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Projectile_EruptingCinder_Elemental_Fire
properties:
  Cost: Action
  'Damage: 4~24': 4d6 Fire
  Details:
  - 'DEX Save (DC 11) (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Fire'
---

# Erupting Cinder

**Erupting Cinder** is an action unique to the [Fire Elemental](../../creatures/fire-elemental.md).

## Description

Stoke a giant cinderball and lob it, bursting in wide explosion and creating a fiery surface.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24**: 4d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 11) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Fire

## Technical details

UID

`Projectile_EruptingCinder_Elemental_Fire`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md)

## Area: Fire

**[Fire](../../core-rules/surfaces/fire-surface.md)**Duration: 1 turnAoE: 2 m (7 ft) Radius Deals 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Burning **[Burning](../../conditions/burning.md)**Duration: 1 turn • Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Fire Elemental](../../creatures/fire-elemental.md)
