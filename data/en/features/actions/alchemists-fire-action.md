---
id: alchemists-fire-action
title_en: Alchemist's Fire (action)
section: features/actions
source_url: https://bg3.wiki/wiki/Alchemist's_Fire_(action)
source_revision: 282512
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Sources of Fire damage
uids:
- Projectile_PLA_FakeAlchemistFire
properties:
  Cost: Bonus Action
  'Damage: 1~4': 1d4 Fire
  Details:
  - 'Range: 30 m (100 ft)'
  - 'Creates Area: Fire'
---

# Alchemist's Fire (action)

**Alchemist's Fire** is a class action available to [Rugan](../../creatures/rugan.md) and [Olly](../../creatures/olly.md) while they have at least one [Alchemist's Fire](../../items/consumables/alchemists-fire.md) in their inventory. It is identical to simply throwing an Alchemist's Fire.

## Description

Hurl a flask of liquid fire that explodes on impact.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 1~4**: 1d4 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - Range: 30 m (100 ft)
  - Creates Area: Fire

## Technical details

UID

`Projectile_PLA_FakeAlchemistFire`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Burning

**[Burning](../../conditions/burning.md)**

Duration: 5 turns

- Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## Area: Fire

**[Fire](../../core-rules/surfaces/fire-surface.md)**Duration: 3 turnsAoE: 3 m (10 ft) Radius Deals 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Burning **[Burning](../../conditions/burning.md)**Duration: 1 turn • Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Rugan](../../creatures/rugan.md) and [Olly](../../creatures/olly.md)
