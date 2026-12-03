---
id: explosion-smokepowder-satchel
title_en: Explosion (Smokepowder Satchel)
section: features/actions
source_url: https://bg3.wiki/wiki/Explosion_(Smokepowder_Satchel)
source_revision: 447423
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Sources of Force damage
- Actions that push or pull
uids:
- Projectile_Bag_Smokepowder
properties:
  Details:
  - 'DEX Save (DC 12) (On Save: Targets take half damage)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Pushes: 3 m (10 ft)'
---

# Explosion (Smokepowder Satchel)

**Explosion** is an item action used by [Smokepowder Satchel](../../items/consumables/smokepowder-satchel.md) when it explodes.

## Description

The smokepowder inside explodes when ignited, damaging everything in the vicinity.

Automatically [Critically Hits](../../core-rules/critical-hit.md) objects and environments.

## Properties

Damage: 12~213d4 + 9 [Force](../../core-rules/damage-types/force.md) (halved on save)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12) (On Save: Targets take half damage)
  - AoE: 6 m (20 ft) Radius
  - Pushes: 3 m (10 ft)

## Technical details

UID

`Projectile_Bag_Smokepowder`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), DisplayInItemTooltip, ImmediateCast, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Other ways to learn:

- Triggered by [Smokepowder Satchel](../../items/consumables/smokepowder-satchel.md) when ignited.

## Notes

- Deals double damage against any object with [Sturdy](../../conditions/sturdy.md), [Medium Toughness](../../conditions/medium-toughness.md), or [Greater Toughness](../../conditions/greater-toughness.md).
