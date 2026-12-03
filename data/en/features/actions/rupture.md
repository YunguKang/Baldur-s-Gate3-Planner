---
id: rupture
title_en: Rupture
section: features/actions
source_url: https://bg3.wiki/wiki/Rupture
source_revision: 402555
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions
- Sources of Bludgeoning damage
- Bugs
- Actions that push or pull
uids:
- Shout_Owlbear_Wildshape_Smash
properties:
  Cost: Action
  'Damage: 2~16': 2d8 Bludgeoning
  Details:
  - 'STR Save (DC 17) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Pushes: 3 m (10 ft)'
  - 'Targets: All other creatures in range'
---

# Rupture

**Rupture** is a [Wild Shape: Owlbear](wild-shape-owlbear.md) action that slams the ground and damages all nearby creatures.

## Description

Rupture the earth, causing debris to tear through nearby objects and creatures.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~16**: 2d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 17) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 4 m (13 ft) Radius
  - Pushes: 3 m (10 ft)
  - Targets: All other creatures in range

## At higher levels

This attack deals scaling bonus damage at higher levels:

- +1d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) at level 4
- +1d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) at level 8
- +1d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) at level 12

## Technical details

UID

`Shout_Owlbear_Wildshape_Smash`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Wild Shape: Owlbear](wild-shape-owlbear.md)

## Notes

- Unlike most actions available while wild shaped, the DC for this attack is fixed and does not scale with the druid's Wisdom.

## Bugs

- On save, this damage is always dealt as magical, regardless whether or not the attacker has [Primal Strike](../passive/primal-strike.md).
- The `Force()` functor used to knockback targets uses the `OriginToTarget` argument, which does not push targets away from the caster in a perpendicular line when used with `Shout_` type spells.
