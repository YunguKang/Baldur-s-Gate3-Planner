---
id: psionic-suggestion-drop
title_en: 'Psionic Suggestion: Drop'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Psionic_Suggestion:_Drop
source_revision: 279092
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Wisdom saving throws
- Actions
uids:
- Target_END_Daisy_Command_Drop
properties:
  Cost: Action
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
---

# Psionic Suggestion: Drop

**Psionic Suggestion: Drop** is a [level 1 enchantment spell](../spells.md). This spell allows spellcasters to order their target to flee, move closer, freeze, drop to the ground, drop their weapon, or be silenced. It cannot be learned by party members.

## Description

Command a creature to drop its weapon on its turn and do nothing else.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_END_Daisy_Command_Drop`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Weapon Dropped!

**[Weapon Dropped!](../../conditions/weapon-dropped.md)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- An enemy has made you drop your weapon to the ground.

## How to learn

Used by creatures: [Dream Guardian](../../creatures/dream-guardian.md)

## Notes

This spell is functionally identical to [Command: Drop](command-drop.md)
