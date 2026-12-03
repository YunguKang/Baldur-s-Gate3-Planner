---
id: glyph-of-warding-sleep
title_en: 'Glyph of Warding: Sleep'
section: spells/level-3
source_url: https://bg3.wiki/wiki/Glyph_of_Warding:_Sleep
source_revision: 433241
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Abjuration spells
- Dexterity saving throws
- Actions
uids:
- Target_GlyphOfWarding_Sleep
- Projectile_GlyphOfWarding_Sleep_Trap
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'DEX Save (On Save: Spell is negated)'
  - 'Range: 9 m (30 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# Glyph of Warding: Sleep

**Glyph of Warding: Sleep** is a [level 3 abjuration spell](../spells.md). This spell is a variant of the Level 3 Abjuration Spell, [Glyph of Warding](glyph-of-warding.md). It allows spellcasters to inscribe a ward which can put enemies to [Sleep](../../conditions/sleeping.md) when triggered.

## Description

The glyph emits a soothing magic that puts everyone within range to [Sleep](../../conditions/sleeping.md) when stepped on by an enemy. Any creatures within the area of effect (that aren't immune to magical sleep) that fail the [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) will be put to Sleep.

The glyph will last until triggered, or until a [Long Rest](../../core-rules/resting.md).

Only one glyph can be active at a time.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Spell is negated)
  - Range: 9 m (30 ft)
  - AoE: 4 m (13 ft) Radius

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UIDs

`Target_GlyphOfWarding_Sleep`

`Projectile_GlyphOfWarding_Sleep_Trap`

Triggered effect

Spell flags

CannotTargetItems, [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [IsTrap](../technical/istrap-spell-flag.md)

## Condition: Sleeping

**[Sleeping](../../conditions/sleeping.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- A sleeping creature cannot move or act.
- Moreover, the creature automatically fails [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), and any attack that hits the creature is a [critical hit](../../core-rules/critical-hit.md) if the attacker is within 1.5 m (5 ft) of the creature.
- Removed by taking damage, becoming [Wet](../../conditions/wet.md), receiving [Help](../../features/actions/help.md) or being [Shoved](../../features/actions/shove.md).

## How to learn

This spell is a variation of:<br>[Glyph of Warding](glyph-of-warding.md)

## Notes

- When a spellcaster is surrounded by enemies, it is usually harmless to catch themselves in the area of Glyph of Warding: Sleep. This is because, should they fall asleep due to the glyph, an ally with the same [initiative](../../core-rules/initiative.md) can immediately [Shove](../../features/actions/shove.md) or [Help](../../features/actions/help.md) the spellcaster awake, and immunity to [Sleeping](../../conditions/sleeping.md) is fairly common, either from [Fey Ancestry](../../features/passive/fey-ancestry.md) or an [Elixir of Peerless Focus](../../items/consumables/elixir-of-peerless-focus.md).
- For other notes about the spell, see [Glyph of Warding](glyph-of-warding.md).
