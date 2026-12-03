---
id: spiderling-burst
title_en: Spiderling Burst
section: features/actions
source_url: https://bg3.wiki/wiki/Spiderling_Burst
source_revision: 335608
source_lastmod: '2026-11-28T13:28:54Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Projectile_LOW_IronThrone_Mizora_ExplodingSpiderlings_Explosion
properties:
  Cost: Action
  'Damage: 3~18': 3d6 Fire
  Details:
  - 'DEX Save (DC 15) (On Save: Targets still take half damage.)'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Fire'
---

# Spiderling Burst

**Spiderling Burst** is an explosion that is triggered by a [Combustion Belly Spiderling](../../creatures/combustion-belly-spiderling.md), either on their turn or when killed.

## Description

The spiderling explodes upon death.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~18**: 3d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15) (On Save: Targets still take half damage.)
  - AoE: 2 m (7 ft) Radius
  - Creates Area: Fire

## Technical details

UID

`Projectile_LOW_IronThrone_Mizora_ExplodingSpiderlings_Explosion`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), ImmediateCast, [IsTrap](../../spells/technical/istrap-spell-flag.md)

## Area: Fire

**[Fire](../../core-rules/surfaces/fire-surface.md)**Duration: 2 turnsAoE: 1 m (3 ft) Radius Deals 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Burning **[Burning](../../conditions/burning.md)**Duration: 1 turn • Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Combustion Belly Spiderling](../../creatures/combustion-belly-spiderling.md)
