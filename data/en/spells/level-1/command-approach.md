---
id: command-approach
title_en: 'Command: Approach'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Command:_Approach
source_revision: 278982
source_lastmod: '2026-11-28T13:23:27Z'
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
- Target_Command_Approach
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
---

# Command: Approach

**Command: Approach** is a [level 1 enchantment spell](../spells.md). This spell is a variant of [Command](command.md). It allows spellcasters to order their target to temporarily approach and do nothing else.

## Description

Command a creature to move toward you on its turn and do nothing else.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affects an additional target for each spell slot level above 1st.

## Technical details

UID

`Target_Command_Approach`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsLinkedSpellContainer](../technical/islinkedspellcontainer-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Command: Approach

**[Command: Approach](../../conditions/command-approach-condition.md)**

Duration: 1 turn

- Has to move toward the spellcaster using the shortest route possible.
- Cannot take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).

## How to learn

This spell is a variation of:<br>[Command](command.md)
