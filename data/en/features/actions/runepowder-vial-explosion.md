---
id: runepowder-vial-explosion
title_en: Runepowder Vial Explosion
section: features/actions
source_url: https://bg3.wiki/wiki/Runepowder_Vial_Explosion
source_revision: 447422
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
- Projectile_UND_Runepowder_Vial_Explosion
properties:
  Details:
  - 'DEX Save (DC 12) (On Save: Targets take half damage)'
  - 'AoE: 18 m (60 ft) Radius'
  - 'Pushes: 6 m (20 ft)'
---

# Runepowder Vial Explosion

> Not to be confused with [Runepowder Barrel Explosion](https://bg3.wiki/wiki/Runepowder_Barrel_Explosion)

**Runepowder Vial Explosion** is an item action used by [Runepowder Vial](https://bg3.wiki/wiki/Runepowder_Vial) when it explodes.

## Description

The runepowder inside explodes when ignited, damaging everything in the vicinity.

Automatically [Critically Hits](https://bg3.wiki/wiki/Critical_hit) objects and environments.

## Properties

Damage: 23~385d4 + 18 [Force](https://bg3.wiki/wiki/Force) (halved on save)

- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 12) (On Save: Targets take half damage)
  - AoE: 18 m (60 ft) Radius
  - Pushes: 6 m (20 ft)

## Technical details

UID

`Projectile_UND_Runepowder_Vial_Explosion`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), DisplayInItemTooltip, ImmediateCast, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Other ways to learn:

- Triggered by [Runepowder Vial](https://bg3.wiki/wiki/Runepowder_Vial) when ignited.

## Bugs

- This action deals an additional flat 23 [Force](https://bg3.wiki/wiki/Force) damage instead of doubling, against any object with [Sturdy](https://bg3.wiki/wiki/Sturdy), [Medium Toughness](https://bg3.wiki/wiki/Medium_Toughness), or [Greater Toughness](https://bg3.wiki/wiki/Greater_Toughness).
