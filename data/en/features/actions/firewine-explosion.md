---
id: firewine-explosion
title_en: Firewine Explosion
section: features/actions
source_url: https://bg3.wiki/wiki/Firewine_Explosion
source_revision: 344227
source_lastmod: '2026-11-28T13:27:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Bugs
uids:
- Projectile_CRE_BreweryKobolds_FirewineBelly_Explosion
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Fire
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take full damage. [ See: Bugs ])'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Creates Area: Fire'
---

# Firewine Explosion

**Firewine Explosion** is an explosion that is triggered when fire ignites the corpse of a [kobold](../../races/kobold.md) affected by [Firewine Belly](../../conditions/firewine-belly.md).

## Description

Fire ignites the alcohol remaining in the corpse, creating an explosion.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take full damage.*[See: Bugs]*)
  - AoE: 4 m (13 ft) Radius
  - Creates Area: Fire

## Technical details

UID

`Projectile_CRE_BreweryKobolds_FirewineBelly_Explosion`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), ImmediateCast, [IsTrap](../../spells/technical/istrap-spell-flag.md)

## Area: Fire

**[Fire](../../core-rules/surfaces/fire-surface.md)**Duration: 3 turnsAoE: 2 m (7 ft) Radius Deals 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Burning **[Burning](../../conditions/burning.md)**Duration: 1 turn • Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Other ways to learn:

- Used when a [kobold](../../races/kobold.md) with the [Firewine Belly](../../conditions/firewine-belly.md) condition is killed with [Fire](../../core-rules/damage-types/fire.md) damage.

## Bugs

- On save, targets take (4d6)/2 [Fire](../../core-rules/damage-types/fire.md) damage instead of (2d6)/2 [Fire](../../core-rules/damage-types/fire.md) damage which is effectively full damage.
