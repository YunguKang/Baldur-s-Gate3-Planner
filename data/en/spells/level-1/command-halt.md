---
id: command-halt
title_en: 'Command: Halt'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Command:_Halt
source_revision: 413340
source_lastmod: '2026-11-28T13:21:54Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Actions
uids:
- Target_Command_Halt
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
---

# Command: Halt

**Command: Halt** is a [level 1 enchantment spell](../spells.md). This spell is a variant of [Command](command.md). It allows spellcasters to order their target temporarily from moving or taking [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).

## Description

Command a creature to halt, preventing it from moving or taking any type of action.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affects an additional target for each spell slot level above 1st.

## Technical details

UID

`Target_Command_Halt`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsLinkedSpellContainer](../technical/islinkedspellcontainer-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Command: Halt

**[Command: Halt](../../conditions/command-halt-condition.md)**

Duration: 1 turn

- Cannot move.
- Cannot take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).

## How to learn

This spell is a variation of:<br>[Command](command.md)
