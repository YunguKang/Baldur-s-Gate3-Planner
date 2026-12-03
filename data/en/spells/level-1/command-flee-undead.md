---
id: command-flee-undead
title_en: 'Command: Flee (Undead)'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Command:_Flee_(Undead)
source_revision: 278987
source_lastmod: '2026-11-28T13:27:13Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Wisdom saving throws
- Actions
uids:
- Target_MAG_Myrkulites_CommandUndead_Flee
properties:
  Cost: Action
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Long rest'
---

# Command: Flee (Undead)

**Command: Flee** is a [level 1 enchantment spell](../spells.md). This spell is a variant of [Exhort the Risen](exhort-the-risen.md) and is similar to the spell [Command: Flee](command-flee.md) except it applies to Undead only. It allows spellcasters to order their Undead target to flee from you.

## Description

Command a creature to flee from you on its turn and do nothing else.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)
  - Recharge: [Long rest](../../core-rules/resting.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_MAG_Myrkulites_CommandUndead_Flee`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsLinkedSpellContainer](../technical/islinkedspellcontainer-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Command: Flee

**[Command: Flee](../../conditions/command-flee-condition.md)**

Duration: 1 turn

- Has to move as far away from the spellcaster by the fastest available means.
- Cannot take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).

## How to learn

This spell is a variation of:<br>[Exhort the Risen](exhort-the-risen.md)
