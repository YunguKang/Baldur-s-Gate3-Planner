---
id: chromatic-orb-cold
title_en: 'Chromatic Orb: Cold'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Chromatic_Orb:_Cold
source_revision: 417047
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
- Sources of Cold damage
uids:
- Projectile_ChromaticOrb_Cold
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 2~16': 2d8 Cold
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Ice'
---

# Chromatic Orb: Cold

> For the monk version, see [Sphere of Elemental Balance: Cold](../../features/actions/sphere-of-elemental-balance-cold.md)

**Chromatic Orb: Cold** is a [level 1 evocation spell](../spells.md). This spell is a variant of [Chromatic Orb](chromatic-orb.md). It allows spellcasters to hurl a globe of cold energy, dealing Cold damage and creating an Ice Surface.

## Description

Hurl a sphere of energy that deals 2d8 [Cold](../../core-rules/damage-types/cold.md) damage and creates an [Ice](../../core-rules/surfaces/ice.md) surface.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 2~16**: 2d8 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Creates Area: Ice

## At higher levels

- [Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d8 [Cold](../../core-rules/damage-types/cold.md) damage for each spell slot level above 1st.

## Technical details

UID

`Projectile_ChromaticOrb_Cold`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Area: Ice

**[Ice](../../core-rules/surfaces/ice.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

This spell is a variation of:<br>[Chromatic Orb](chromatic-orb.md)
