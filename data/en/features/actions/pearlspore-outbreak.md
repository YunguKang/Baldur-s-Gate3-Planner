---
id: pearlspore-outbreak
title_en: Pearlspore Outbreak
section: features/actions
source_url: https://bg3.wiki/wiki/Pearlspore_Outbreak
source_revision: 341248
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Sources of Poison damage
uids:
- Projectile_LOW_Hag_Mushroom_MushroomExplosion
properties:
  Details:
  - CON Save (DC 10)
  - 'AoE: 6 m (20 ft) Radius'
  - 'Creates Area: Poison Cloud'
  - 'Duration: 10 turns'
---

# Pearlspore Outbreak

**Pearlspore Outbreak** is a class action. It is triggered automatically when a [Pearlspore Bell](../../world/pearlspore-bell.md) is destroyed on Tactician [difficulty](../../core-rules/difficulty.md).

## Description

Explode in a poisonous miasma that lingers behind.

## Properties

Damage: 16~9616d6 [Poison](../../core-rules/damage-types/poison.md)

- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 10)
  - AoE: 6 m (20 ft) Radius
  - Creates Area: Poison Cloud
  - Duration: 10 turns

## Technical details

UID

`Projectile_LOW_Hag_Mushroom_MushroomExplosion`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), ImmediateCast, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Area: Poison Cloud

**[Poison Cloud](../../core-rules/surfaces/poison-cloud.md)**Duration: 10 turnsAoE: 6 m (20 ft) Radius Chance to set Poisoned. Type: [Cloud](../../core-rules/areas.md) Condition: Poisoned **[Poisoned](../../conditions/poisoned.md)**Duration: 1 turn[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## How to learn

Used by creatures: [Pearlspore Bell](../../world/pearlspore-bell.md)
