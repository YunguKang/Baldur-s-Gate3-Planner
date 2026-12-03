---
id: sphere-of-elemental-balance-poison
title_en: 'Sphere of Elemental Balance: Poison'
section: features/actions
source_url: https://bg3.wiki/wiki/Sphere_of_Elemental_Balance:_Poison
source_revision: 448484
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged spell attacks
- Actions
- Ki actions
- Sources of Poison damage
uids:
- Projectile_ChromaticOrb_Poison_Monk
properties:
  Cost: Action + 2 Ki Points
  'Damage: 2~16': 2d8 Poison
  Details:
  - Ranged Spell Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Simple Toxin'
---

# Sphere of Elemental Balance: Poison

**Sphere of Elemental Balance: Poison** is an action that allows a Way of the Four Elements monk to launch a sphere of [Poison](../../core-rules/damage-types/poison.md) elemental energy which damages the target and leaves a lingering toxic pool behind. This action is the monk's equivalent of [Chromatic Orb: Poison](../../spells/level-1/chromatic-orb-poison.md).

## Description

Hurl poisonous energy that damages the target and creates a bubbling surface to [Poison](../../conditions/simple-toxin-condition.md) creatures.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 2 [Ki Points](../other/ki-point.md)
- **Damage: 2~16**: 2d8 [Poison](../../core-rules/damage-types/poison.md)
- **Details**
  - Ranged Spell [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Creates Area: Simple Toxin

## Technical details

UID

`Projectile_ChromaticOrb_Poison_Monk`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Martial Arts: Unarmed Strike

**[Martial Arts: Unarmed Strike](../../conditions/martial-arts-unarmed-strike.md)**

Duration: 1 turn

- You can make an unarmed attack as a [Bonus Action](../../core-rules/resources.md) this turn.

## Area: Simple Toxin

**[Simple Toxin](../../core-rules/surfaces/simple-toxin-surface.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Applies Poisoned. Type: [Surface](../../core-rules/areas.md) Condition: Simple Toxin **[Simple Toxin](../../conditions/simple-toxin-condition.md)**Duration: 1 turn[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Affected entity takes 1d4 [Poison](../../core-rules/damage-types/poison.md) damage at the end of its next turn.

## How to learn

This spell is a variation of:<br>[Sphere of Elemental Balance](sphere-of-elemental-balance.md)

## Notes

- Even though the tooltip description says it poisons creatures, it actually applies the [Simple Toxin](../../conditions/simple-toxin-condition.md) condition instead of the normal [Poisoned](../../conditions/poisoned.md) condition.
