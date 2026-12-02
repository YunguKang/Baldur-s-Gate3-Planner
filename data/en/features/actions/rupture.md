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

**Rupture** is a [Wild Shape: Owlbear](https://bg3.wiki/wiki/Wild_Shape:_Owlbear) action that slams the ground and damages all nearby creatures.

## Description

Rupture the earth, causing debris to tear through nearby objects and creatures.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~16**: 2d8 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 17) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 4 m (13 ft) Radius
  - Pushes: 3 m (10 ft)
  - Targets: All other creatures in range

## At higher levels

This attack deals scaling bonus damage at higher levels:

- +1d4 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) at level 4
- +1d6 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) at level 8
- +1d8 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) at level 12

## Technical details

UID

`Shout_Owlbear_Wildshape_Smash`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## How to learn

Used by creatures: [Wild Shape: Owlbear](https://bg3.wiki/wiki/Wild_Shape:_Owlbear)

## Notes

- Unlike most actions available while wild shaped, the DC for this attack is fixed and does not scale with the druid's Wisdom.

## Bugs

- On save, this damage is always dealt as magical, regardless whether or not the attacker has [Primal Strike](https://bg3.wiki/wiki/Primal_Strike).
- The `Force()` functor used to knockback targets uses the `OriginToTarget` argument, which does not push targets away from the caster in a perpendicular line when used with `Shout_` type spells.
