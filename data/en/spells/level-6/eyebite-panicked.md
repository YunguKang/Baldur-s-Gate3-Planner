---
id: eyebite-panicked
title_en: 'Eyebite: Panicked'
section: spells/level-6
source_url: https://bg3.wiki/wiki/Eyebite:_Panicked
source_revision: 447861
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
- Target_Eyebite_Panicked
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Eyebite: Panicked

**Eyebite: Panicked** is a [level 6 necromancy spell](../spells.md). It allows the caster to scare enemies for up to 10 turns.

## Description

Strike [Fear](../../conditions/fearful.md) deep into a creature's heart.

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

`Target_Eyebite_Panicked`

Spell flags

CannotTargetItems, CannotTargetTerrain, [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Fearful (Eyebite)

**[Fearful](../../conditions/fearful-eyebite.md)**

Duration: 10 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).
- It must run from the source of its fear and cannot take any additional actions.
- Targets can make a [Saving Throw](../../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear.

## Condition: Eyebite

**[Eyebite](../../conditions/eyebite-condition.md)**

Duration: 10 turns

- Entity can recast [Eyebite](eyebite.md) without expending a [spell slot](../spells.md).

## How to learn

Used by creatures: [Chatterteeth](../../creatures/chatterteeth.md)

This spell is a variation of:<br>[Eyebite](eyebite.md)

## Notes

- This spell is not affected by features that impart [Advantage](../../core-rules/advantage.md) or [Disadvantage](../../core-rules/advantage.md) on saving throws against being [Frightened](../../conditions/frightened.md), such as [Countercharm](../../features/actions/countercharm.md) or [Shield of the Undevout](../../equipment/shields/shield-of-the-undevout.md).
