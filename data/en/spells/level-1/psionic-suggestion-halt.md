---
id: psionic-suggestion-halt
title_en: 'Psionic Suggestion: Halt'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Psionic_Suggestion:_Halt
source_revision: 279095
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Wisdom saving throws
- Actions
- Bugs
uids:
- Target_END_Daisy_Command_Halt
properties:
  Cost: Action
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
---

# Psionic Suggestion: Halt

**Psionic Suggestion: Halt** is a [level 1 enchantment spell](../spells.md). This spell allows spellcasters to order their target to temporarily fall Prone and do nothing else. It cannot be learned by party members.

## Description

Command a creature to fall [Prone](../../conditions/prone.md) on its turn and do nothing else.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_END_Daisy_Command_Halt`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Command: Grovel

**[Command: Grovel](../../conditions/command-grovel-condition.md)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a grovelling creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.

## How to learn

Used by creatures: [Dream Guardian](../../creatures/dream-guardian.md)

## Bugs

- This spell appears to wrongly copy [Command: Grovel](command-grovel.md) instead of [Command: Halt](command-halt.md).
