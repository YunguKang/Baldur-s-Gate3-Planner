---
id: glyph-of-warding-thunder
title_en: 'Glyph of Warding: Thunder'
section: spells/level-3
source_url: https://bg3.wiki/wiki/Glyph_of_Warding:_Thunder
source_revision: 433249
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
- Sources of Thunder damage
uids:
- Target_GlyphOfWarding_Thunder
- Projectile_GlyphOfWarding_Thunder_Trap
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 5~40': 5d8 Thunder
  Details:
  - 'DEX Save (On Save: Targets still take half damage)'
  - 'Range: 9 m (30 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# Glyph of Warding: Thunder

**Glyph of Warding: Thunder** is a [level 3 abjuration spell](../spells.md). This spell is a variant of the Level 3 Abjuration Spell, [Glyph of Warding](glyph-of-warding.md). It allows spellcasters to inscribe a ward which explodes and deals Thunder damage to enemies when triggered.

## Description

The glyph explodes, dealing [Thunder](../../core-rules/damage-types/thunder.md) damage to enemies in the vicinity. Creatures who pass the [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) still take half damage.

The glyph will last until triggered, or until a [Long Rest](../../core-rules/resting.md).

Only one glyph can be active at a time.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Damage: 5~40**: 5d8 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage)
  - Range: 9 m (30 ft)
  - AoE: 4 m (13 ft) Radius

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d8 [Thunder](../../core-rules/damage-types/thunder.md) damage for each spell slot level above 3rd.

## Technical details

UIDs

`Target_GlyphOfWarding_Thunder`

`Projectile_GlyphOfWarding_Thunder_Trap`

Triggered effect

Spell flags

[CanAreaDamageEvade](../technical/canareadamageevade-spell-flag.md), CannotTargetItems, [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [IsTrap](../technical/istrap-spell-flag.md)

## How to learn

This spell is a variation of:<br>[Glyph of Warding](glyph-of-warding.md)

## Notes

- For other notes about the spell, see [Glyph of Warding](glyph-of-warding.md).
