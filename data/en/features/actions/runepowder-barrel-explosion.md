---
id: runepowder-barrel-explosion
title_en: Runepowder Barrel Explosion
section: features/actions
source_url: https://bg3.wiki/wiki/Runepowder_Barrel_Explosion
source_revision: 447441
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Sources of Force damage
- Bugs
- Actions that push or pull
uids:
- Projectile_UND_Runepowder_Barrel_Explosion
properties:
  Details:
  - 'DEX Save (DC 12) (On Save: Targets take half damage)'
  - 'AoE: 18 m (60 ft) Radius'
  - 'Pushes: 6 m (20 ft)'
---

# Runepowder Barrel Explosion

> Not to be confused with [Runepowder Vial Explosion](runepowder-vial-explosion.md)

**Runepowder Barrel Explosion** is an item action used by [Runepowder Barrel](../../items/consumables/runepowder-barrel.md) or [Runepowder Bomb](../../items/consumables/runepowder-bomb.md) when they explode.

## Description

The runepowder inside explodes when ignited, damaging everything in the vicinity.

Automatically [Critically Hits](../../core-rules/critical-hit.md) objects and environments.

## Properties

Damage: 50~12010d8 + 40 [Force](../../core-rules/damage-types/force.md) (halved on save)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12) (On Save: Targets take half damage)
  - AoE: 18 m (60 ft) Radius
  - Pushes: 6 m (20 ft)

## Technical details

UID

`Projectile_UND_Runepowder_Barrel_Explosion`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), DisplayInItemTooltip, ImmediateCast, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Other ways to learn:

- Triggered by [Runepowder Barrel](../../items/consumables/runepowder-barrel.md) when ignited.
- Triggered by [Runepowder Bomb](../../items/consumables/runepowder-bomb.md) when ignited.

## Notes

- Damage to a character caught in the blast is 85 [Force](../../core-rules/damage-types/force.md) on average, or half that on a successful saving throw. [Link to statistical distribution](https://anydice.com/program/3f92f).

## Bugs

- This action deals an additional flat 23 [Force](../../core-rules/damage-types/force.md) damage instead of doubling, against any object with [Sturdy](../../conditions/sturdy.md), [Medium Toughness](../../conditions/medium-toughness.md), or [Greater Toughness](../../conditions/greater-toughness.md).
