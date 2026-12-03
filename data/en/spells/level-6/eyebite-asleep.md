---
id: eyebite-asleep
title_en: 'Eyebite: Asleep'
section: spells/level-6
source_url: https://bg3.wiki/wiki/Eyebite:_Asleep
source_revision: 447860
source_lastmod: '2026-11-28T13:23:53Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Necromancy spells
- Wisdom saving throws
- Actions
uids:
- Target_Eyebite_Asleep
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Eyebite: Asleep

**Eyebite: Asleep** is a [level 6 necromancy spell](../spells.md). It allows the caster to repeatedly force enemies asleep.

## Description

Put a creature to [sleep](../../conditions/sleeping.md).

The condition ends upon taking damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Eyebite_Asleep`

Spell flags

CannotTargetItems, CannotTargetTerrain, [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Sleeping

**[Sleeping](../../conditions/sleeping.md)**

Duration: 10 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- A sleeping creature cannot move or act.
- Moreover, the creature automatically fails [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), and any attack that hits the creature is a [critical hit](../../core-rules/critical-hit.md) if the attacker is within 1.5 m (5 ft) of the creature.
- Removed by taking damage, becoming [Wet](../../conditions/wet.md), receiving [Help](../../features/actions/help.md) or being [Shoved](../../features/actions/shove.md).

## Condition: Eyebite

**[Eyebite](../../conditions/eyebite-condition.md)**

Duration: 10 turns

- Entity can recast [Eyebite](eyebite.md) without expending a [spell slot](../spells.md).

## How to learn

Used by creatures: [Chatterteeth](../../creatures/chatterteeth.md)

This spell is a variation of:<br>[Eyebite](eyebite.md)
