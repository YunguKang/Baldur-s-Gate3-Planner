---
id: explosion-oil-barrel
title_en: Explosion (Oil Barrel)
section: features/actions
source_url: https://bg3.wiki/wiki/Explosion_(Oil_Barrel)
source_revision: 447408
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Sources of Fire damage
- Actions that push or pull
uids:
- Projectile_Barrel_Explosion
properties:
  Details:
  - 'DEX Save (DC 12) (On Save: Targets take half damage)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Pushes: 3 m (10 ft)'
---

# Explosion (Oil Barrel)

**Explosion** is an item action used by [Oil Barrel](../../items/consumables/oil-barrel.md) or [Nautiloid Tank](../../items/consumables/nautiloid-tank.md) when it explodes.

## Description

The oil inside explodes when ignited, damaging everything in the vicinity.

## Properties

Damage: 6~366d6 [Fire](../../core-rules/damage-types/fire.md) (halved on save)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12) (On Save: Targets take half damage)
  - AoE: 6 m (20 ft) Radius
  - Pushes: 3 m (10 ft)

## Technical details

UID

`Projectile_Barrel_Explosion`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), ImmediateCastImmediateCast, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Other ways to learn:

- Triggered by [Oil Barrel](../../items/consumables/oil-barrel.md) or [Nautiloid Tank](../../items/consumables/nautiloid-tank.md) when ignited.
