---
id: chromatic-orb-poison
title_en: 'Chromatic Orb: Poison'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Chromatic_Orb:_Poison
source_revision: 417049
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Poison damage
uids:
- Projectile_ChromaticOrb_Poison
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 2~16': 2d8 Poison
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Simple Toxin'
---

# Chromatic Orb: Poison

> For the monk version, see [Sphere of Elemental Balance: Poison](../../features/actions/sphere-of-elemental-balance-poison.md)

**Chromatic Orb: Poison** is a [level 1 evocation spell](../spells.md). This spell is a variant of [Chromatic Orb](chromatic-orb.md). It allows spellcasters to hurl an orb of poison, dealing Poison damage and creating a Poison Surface.

## Description

Hurl poisonous energy that damages the target and creates a bubbling surface to [Poison](../../conditions/poisoned.md) creatures.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 2~16**: 2d8 [Poison](../../core-rules/damage-types/poison.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Creates Area: Simple Toxin

## At higher levels

- [Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d8 [Poison](../../core-rules/damage-types/poison.md) damage for each spell slot level above 1st.

## Technical details

UID

`Projectile_ChromaticOrb_Poison`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Area: Simple Toxin

**[Simple Toxin](../../core-rules/surfaces/simple-toxin-surface.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Applies Poisoned. Type: [Surface](../../core-rules/areas.md) Condition: Simple Toxin **[Simple Toxin](../../conditions/simple-toxin-condition.md)**Duration: 1 turn[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Affected entity takes 1d4 [Poison](../../core-rules/damage-types/poison.md) damage at the end of its next turn.

## How to learn

This spell is a variation of:<br>[Chromatic Orb](chromatic-orb.md)
