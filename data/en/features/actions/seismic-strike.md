---
id: seismic-strike
title_en: Seismic Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Seismic_Strike
source_revision: 403441
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Bludgeoning damage
- Bugs
- Actions that push or pull
uids:
- Shout_SeismicStrike_Elemental_Earth
properties:
  Cost: Action
  'Damage: 4~24': 4d6 Bludgeoning
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Pushes: 3 m (10 ft)'
  - 'Targets: All creatures in range'
  - 'Duration: 3 turns'
---

# Seismic Strike

**Seismic Strike** is an action unique to [Earth Elementals](../../creatures/earth-elemental.md). It lets them create a quake that damages and slows nearby creatures.

## Description

Bring down your arms like stone slabs, smashing nearby creatures, pushing them back 3m / 10ft, and making them wobble on [Trembling Legs](../../conditions/trembling-legs.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24**: 4d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 4 m (13 ft) Radius
  - Pushes: 3 m (10 ft)
  - Targets: All creatures in range
  - Duration: 3 turns

## Technical details

UID

`Shout_SeismicStrike_Elemental_Earth`

Spell flags

[IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Trembling Legs

**[Trembling Legs](../../conditions/trembling-legs.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity is still wobbling on unsteady legs. Its [movement speed](../../core-rules/resources.md) is reduced by 2.5 m (8 ft), and its [Dexterity](../../core-rules/abilities/dexterity.md) is reduced by 1.

## How to learn

Used by creatures: [Earth Elemental](../../creatures/earth-elemental.md)

## Notes

- Unlike [Quake](quake.md), this attack affects floating creatures, such as [Mud Mephits](../../creatures/mud-mephit.md).

## Bugs

- The `Force()` functor used to knockback targets uses the `OriginToTarget` argument, which does not push targets away from the caster in a perpendicular line when used with `Shout_` type spells.
