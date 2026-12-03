---
id: chromatic-orb-acid
title_en: 'Chromatic Orb: Acid'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Chromatic_Orb:_Acid
source_revision: 417046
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
- Sources of Acid damage
uids:
- Projectile_ChromaticOrb_Acid
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 2~16': 2d8 Acid
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Acid'
---

# Chromatic Orb: Acid

> For the monk version, see [Sphere of Elemental Balance: Acid](../../features/actions/sphere-of-elemental-balance-acid.md)

**Chromatic Orb: Acid** is a [level 1 evocation spell](../spells.md). This spell is a variant of [Chromatic Orb](chromatic-orb.md). It allows spellcasters to hurl a globe of acid, dealing Acid damage and creating an Acid Surface.

## Description

Hurl a sphere of energy that deals 2d8 [Acid](../../core-rules/damage-types/acid.md) damage and creates an [Acid](../../core-rules/surfaces/acid-surface.md) surface.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 2~16**: 2d8 [Acid](../../core-rules/damage-types/acid.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Creates Area: Acid

## At higher levels

- [Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d8 [Acid](../../core-rules/damage-types/acid.md) damage for each spell slot level above 1st.

## Technical details

UID

`Projectile_ChromaticOrb_Acid`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Area: Acid

**[Acid](../../core-rules/surfaces/acid-surface.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Reduces [Armour Class](../../core-rules/armour-class.md) by 2. Type: [Surface](../../core-rules/areas.md) Condition: Acid **[Acid](../../conditions/acid-condition.md)**Duration: Whilst on surface • Reduces [Armour Class](../../core-rules/armour-class.md) by 2.

## How to learn

This spell is a variation of:<br>[Chromatic Orb](chromatic-orb.md)
