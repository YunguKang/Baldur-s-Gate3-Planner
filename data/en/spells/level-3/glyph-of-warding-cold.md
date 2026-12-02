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

**Glyph of Warding: Cold** is a [level 3 abjuration spell](https://bg3.wiki/wiki/Spells). This spell is a variant of the Level 3 Abjuration Spell, [Glyph of Warding](https://bg3.wiki/wiki/Glyph_of_Warding). It allows spellcasters to inscribe a ward which explodes and deals Cold damage to enemies when triggered.

## Description

The glyph explodes, dealing [Cold](https://bg3.wiki/wiki/Cold) damage to enemies in the vicinity. Creatures who pass the [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) still take half damage.

The glyph will last until triggered, or until a [Long Rest](https://bg3.wiki/wiki/Long_Rest).

Only one glyph can be active at a time.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 5~40**: 5d8 [Cold](https://bg3.wiki/wiki/Cold)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Targets still take half damage)
  - Range: 9 m (30 ft)
  - AoE: 4 m (13 ft) Radius

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Casting this spell at a higher level deals an extra 1d8 [Cold](https://bg3.wiki/wiki/Cold) damage for each spell slot level above 3rd.

## Technical details

UIDs

`Target_GlyphOfWarding_Cold`

`Projectile_GlyphOfWarding_Cold_Trap`

Triggered effect

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [IsTrap](https://bg3.wiki/wiki/IsTrap_(spell_flag))

## How to learn

This spell is a variation of:<br>[Glyph of Warding](https://bg3.wiki/wiki/Glyph_of_Warding)

## Notes

- For other notes about the spell, see [Glyph of Warding](https://bg3.wiki/wiki/Glyph_of_Warding).

## Bugs

- If cast on a wet surface to create [Ice](https://bg3.wiki/wiki/Ice), the DC to avoid falling [Prone](https://bg3.wiki/wiki/Prone) from the Ice surface is based on the entity which created the wet surface instead of the spell's caster.
  - For example, if a druid casts [Create Water](https://bg3.wiki/wiki/Create_Water) and a wizard casts Glyph of Warding: Cold, the DC to avoid Ice's Prone would be: 8+druid's INT modifier+druid's proficiency bonus+other bonuses, instead of 8+wizard's INT Modifier+wizard's proficiency bonus+other bonuses.
  - The saving throw is only based on [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) if the water first had contact with enemies (e.g., casting Create Water on top of them), otherwise, if water is created or thrown to the ground and then frozen by this spell, the Prone saving throw has the default DC of 12.
