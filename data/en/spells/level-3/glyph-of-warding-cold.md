---
id: glyph-of-warding-cold
title_en: 'Glyph of Warding: Cold'
section: spells/level-3
source_url: https://bg3.wiki/wiki/Glyph_of_Warding:_Cold
source_revision: 433246
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Actions
- Sources of Cold damage
- Bugs
uids:
- Target_GlyphOfWarding_Cold
- Projectile_GlyphOfWarding_Cold_Trap
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 5~40': 5d8 Cold
  Details:
  - 'DEX Save (On Save: Targets still take half damage)'
  - 'Range: 9 m (30 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# Glyph of Warding: Cold

**Glyph of Warding: Cold** is a [level 3 abjuration spell](../spells.md). This spell is a variant of the Level 3 Abjuration Spell, [Glyph of Warding](glyph-of-warding.md). It allows spellcasters to inscribe a ward which explodes and deals Cold damage to enemies when triggered.

## Description

The glyph explodes, dealing [Cold](../../core-rules/damage-types/cold.md) damage to enemies in the vicinity. Creatures who pass the [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) still take half damage.

The glyph will last until triggered, or until a [Long Rest](../../core-rules/resting.md).

Only one glyph can be active at a time.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Damage: 5~40**: 5d8 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage)
  - Range: 9 m (30 ft)
  - AoE: 4 m (13 ft) Radius

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d8 [Cold](../../core-rules/damage-types/cold.md) damage for each spell slot level above 3rd.

## Technical details

UIDs

`Target_GlyphOfWarding_Cold`

`Projectile_GlyphOfWarding_Cold_Trap`

Triggered effect

Spell flags

[CanAreaDamageEvade](../technical/canareadamageevade-spell-flag.md), CannotTargetItems, [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [IsTrap](../technical/istrap-spell-flag.md)

## How to learn

This spell is a variation of:<br>[Glyph of Warding](glyph-of-warding.md)

## Notes

- For other notes about the spell, see [Glyph of Warding](glyph-of-warding.md).

## Bugs

- If cast on a wet surface to create [Ice](../../core-rules/surfaces/ice.md), the DC to avoid falling [Prone](../../conditions/prone.md) from the Ice surface is based on the entity which created the wet surface instead of the spell's caster.
  - For example, if a druid casts [Create Water](../level-1/create-water.md) and a wizard casts Glyph of Warding: Cold, the DC to avoid Ice's Prone would be: 8+druid's INT modifier+druid's proficiency bonus+other bonuses, instead of 8+wizard's INT Modifier+wizard's proficiency bonus+other bonuses.
  - The saving throw is only based on [spell save DC](../../core-rules/dice-rolls.md) if the water first had contact with enemies (e.g., casting Create Water on top of them), otherwise, if water is created or thrown to the ground and then frozen by this spell, the Prone saving throw has the default DC of 12.
