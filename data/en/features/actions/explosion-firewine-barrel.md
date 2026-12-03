---
id: explosion-firewine-barrel
title_en: Explosion (Firewine Barrel)
section: features/actions
source_url: https://bg3.wiki/wiki/Explosion_(Firewine_Barrel)
source_revision: 447371
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Sources of Fire damage
- Actions that push or pull
uids:
- Projectile_AlcoholBarrel
properties:
  Details:
  - 'DEX Save (DC 14) (On Save: Targets take half damage)'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Pushes: 3 m (10 ft)'
---

# Explosion (Firewine Barrel)

**Explosion** is an item action used by [Firewine Barrel](../../items/consumables/firewine-barrel.md) when it explodes.

## Properties

Damage: 4~244d6 [Fire](../../core-rules/damage-types/fire.md) (halved on save)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14) (On Save: Targets take half damage)
  - AoE: 4 m (13 ft) Radius
  - Pushes: 3 m (10 ft)

## Technical details

UID

`Projectile_AlcoholBarrel`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), ImmediateCast, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Other ways to learn:

- Triggered by [Firewine Barrel](../../items/consumables/firewine-barrel.md) when ignited.
