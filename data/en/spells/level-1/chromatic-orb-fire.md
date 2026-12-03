---
id: chromatic-orb-fire
title_en: 'Chromatic Orb: Fire'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Chromatic_Orb:_Fire
source_revision: 417048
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
- Sources of Fire damage
uids:
- Projectile_ChromaticOrb_Fire
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 2~16': 2d8 Fire
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Fire'
---

# Chromatic Orb: Fire

> For the monk version, see [Sphere of Elemental Balance: Fire](../../features/actions/sphere-of-elemental-balance-fire.md)

**Chromatic Orb: Fire** is a [level 1 evocation spell](../spells.md). This spell is a variant of [Chromatic Orb](chromatic-orb.md). It allows spellcasters to hurl a ball of fire, dealing Fire damage and creating a Fire Surface.

## Description

Hurl a sphere of energy that deals 2d8 [Fire](../../core-rules/damage-types/fire.md) damage and creates a [Fire](../../core-rules/surfaces/fire-surface.md) surface.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 2~16**: 2d8 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Creates Area: Fire

## At higher levels

- [Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d8 [Fire](../../core-rules/damage-types/fire.md) damage for each spell slot level above 1st.

## Technical details

UID

`Projectile_ChromaticOrb_Fire`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Area: Fire

**[Fire](../../core-rules/surfaces/fire-surface.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Deals 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Burning **[Burning](../../conditions/burning.md)**Duration: 1 turn • Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

This spell is a variation of:<br>[Chromatic Orb](chromatic-orb.md)
