---
id: death-burst-fire
title_en: Death Burst (Fire)
section: features/actions
source_url: https://bg3.wiki/wiki/Death_Burst_(Fire)
source_revision: 417597
source_lastmod: '2026-11-28T13:27:46Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Sources of Fire damage
uids:
- Projectile_DeathBurst_MagmaMephit
properties:
  Details:
  - 'DEX Save (DC 11) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Fire'
---

# Death Burst (Fire)

> This article is about the action explosion component of the Magma Mephit's Death Burst. For the corresponding passive feature, see [Death Burst: Fire](../passive/death-burst-fire.md). For other variants of Death Burst, see [Death Burst](../passive/death-burst.md).

**Death Burst** is a [Magma Mephit](../../creatures/magma-mephit.md) class action used when it dies. The Magma Mephit explodes, dealing 2d6 [Fire](../../core-rules/damage-types/fire.md) damage to nearby creatures and igniting the ground.

## Description

Explode in a burst of fire.

## Properties

Damage: 2~122d6 [Fire](../../core-rules/damage-types/fire.md)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 11) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 2 m (7 ft) Radius
  - Creates Area: Fire

## Technical details

UID

`Projectile_DeathBurst_MagmaMephit`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsTrap](../../spells/technical/istrap-spell-flag.md)

## Area: Fire

**[Fire](../../core-rules/surfaces/fire-surface.md)**AoE: 3 m (10 ft) Radius Deals 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Burning **[Burning](../../conditions/burning.md)**Duration: 1 turn • Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Magma Mephit](../../creatures/magma-mephit.md)

## Notes

- Unlike the corresponding [Death Burst (Cold)](death-burst-cold.md) and [Death Burst (Mud)](death-burst-mud.md), this version of Death Burst cannot be triggered manually to deal double damage.
