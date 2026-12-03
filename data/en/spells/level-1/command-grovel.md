---
id: command-grovel
title_en: 'Command: Grovel'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Command:_Grovel
source_revision: 327674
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
- Target_Command_Grovel
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
---

# Command: Grovel

**Command: Grovel** is a [level 1 enchantment spell](../spells.md). It allows spellcasters to order their target to temporarily fall Prone and do nothing else.

## Description

Command a creature to fall [Prone](../../conditions/prone.md) immediately and do nothing else.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affects an additional target for each spell slot level above 1st.

## Technical details

UID

`Target_Command_Grovel`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsLinkedSpellContainer](../technical/islinkedspellcontainer-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Command: Grovel

**[Command: Grovel](../../conditions/command-grovel-condition.md)**

Duration: 1 turn

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a grovelling creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.

## How to learn

This spell is a variation of:<br>[Command](command.md)
