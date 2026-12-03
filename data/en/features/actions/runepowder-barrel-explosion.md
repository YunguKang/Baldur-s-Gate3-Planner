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

> Not to be confused with [Runepowder Vial Explosion](https://bg3.wiki/wiki/Runepowder_Vial_Explosion)

**Runepowder Barrel Explosion** is an item action used by [Runepowder Barrel](https://bg3.wiki/wiki/Runepowder_Barrel) or [Runepowder Bomb](https://bg3.wiki/wiki/Runepowder_Bomb) when they explode.

## Description

The runepowder inside explodes when ignited, damaging everything in the vicinity.

Automatically [Critically Hits](https://bg3.wiki/wiki/Critical_hit) objects and environments.

## Properties

Damage: 50~12010d8 + 40 [Force](https://bg3.wiki/wiki/Force) (halved on save)

- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 12) (On Save: Targets take half damage)
  - AoE: 18 m (60 ft) Radius
  - Pushes: 6 m (20 ft)

## Technical details

UID

`Projectile_UND_Runepowder_Barrel_Explosion`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), DisplayInItemTooltip, ImmediateCast, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Other ways to learn:

- Triggered by [Runepowder Barrel](https://bg3.wiki/wiki/Runepowder_Barrel) when ignited.
- Triggered by [Runepowder Bomb](https://bg3.wiki/wiki/Runepowder_Bomb) when ignited.

## Notes

- Damage to a character caught in the blast is 85 [Force](https://bg3.wiki/wiki/Force) on average, or half that on a successful saving throw. [Link to statistical distribution](https://anydice.com/program/3f92f).

## Bugs

- This action deals an additional flat 23 [Force](https://bg3.wiki/wiki/Force) damage instead of doubling, against any object with [Sturdy](https://bg3.wiki/wiki/Sturdy), [Medium Toughness](https://bg3.wiki/wiki/Medium_Toughness), or [Greater Toughness](https://bg3.wiki/wiki/Greater_Toughness).
