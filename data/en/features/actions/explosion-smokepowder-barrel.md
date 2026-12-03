---
id: explosion-smokepowder-barrel
title_en: Explosion (Smokepowder Barrel)
section: features/actions
source_url: https://bg3.wiki/wiki/Explosion_(Smokepowder_Barrel)
source_revision: 447409
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Sources of Force damage
- Actions that push or pull
uids:
- Projectile_Barrel_Explosion_Smokepowder
properties:
  Details:
  - 'DEX Save (DC 12) (On Save: Targets take half damage)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Pushes: 6 m (20 ft)'
---

# Explosion (Smokepowder Barrel)

**Explosion** is an item action used by [Smokepowder Barrel](https://bg3.wiki/wiki/Smokepowder_Barrel) when it explodes.

## Description

The smokepowder inside explodes when ignited, damaging everything in the vicinity.

## Properties

Damage: 22~344d4 + 18 [Force](https://bg3.wiki/wiki/Force) (halved on save)

- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 12) (On Save: Targets take half damage)
  - AoE: 6 m (20 ft) Radius
  - Pushes: 6 m (20 ft)

## Technical details

UID

`Projectile_Barrel_Explosion_Smokepowder`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), DisplayInItemTooltip, ImmediateCast, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Other ways to learn:

- Triggered by [Smokepowder Barrel](https://bg3.wiki/wiki/Smokepowder_Barrel) when ignited.

## Notes

- Deals double damage against any object with [Sturdy](https://bg3.wiki/wiki/Sturdy), [Medium Toughness](https://bg3.wiki/wiki/Medium_Toughness), or [Greater Toughness](https://bg3.wiki/wiki/Greater_Toughness).
