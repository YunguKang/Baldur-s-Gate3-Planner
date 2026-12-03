---
id: chromatic-orb-lightning
title_en: 'Chromatic Orb: Lightning'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Chromatic_Orb:_Lightning
source_revision: 330865
source_lastmod: '2026-11-28T13:21:54Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Lightning damage
uids:
- Projectile_ChromaticOrb_Lightning
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 2~16': 2d8 Lightning
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Electrified Water'
---

# Chromatic Orb: Lightning

**Chromatic Orb: Lightning** is a [level 1 evocation spell](../spells.md). This spell is a variant of [Chromatic Orb](chromatic-orb.md). It allows spellcasters to hurl a ball of electricity, dealing Lightning damage and creating an Electrified Surface.

## Description

Hurl a sphere of energy that deals 2d8 [Lightning](../../core-rules/damage-types/lightning.md) damage and creates an [Electrified Water](../../core-rules/surfaces/electrified-water.md) surface.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 2~16**: 2d8 [Lightning](../../core-rules/damage-types/lightning.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Creates Area: Electrified Water

## At higher levels

- [Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d8 [Lightning](../../core-rules/damage-types/lightning.md) damage for each spell slot level above 1st.

## Technical details

UID

`Projectile_ChromaticOrb_Lightning`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Area: Electrified Water

**[Electrified Water](../../core-rules/surfaces/electrified-water.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Deals 1d4 [Lightning](../../core-rules/damage-types/lightning.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Electrocuted **[Electrocuted](../../conditions/electrocuted.md)**Duration: Whilst on surface • Takes 1d4 [Lightning](../../core-rules/damage-types/lightning.md) damage at the start of each turn.

## How to learn

This spell is a variation of:<br>[Chromatic Orb](chromatic-orb.md)
