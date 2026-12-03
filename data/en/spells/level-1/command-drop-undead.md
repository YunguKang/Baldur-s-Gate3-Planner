---
id: command-drop-undead
title_en: 'Command: Drop (Undead)'
section: spells/level-1
source_url: https://bg3.wiki/wiki/Command:_Drop_(Undead)
source_revision: 278985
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
- Target_MAG_Myrkulites_CommandUndead_Drop
properties:
  Cost: Action
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Long rest'
---

# Command: Drop (Undead)

**Command: Drop** is a [level 1 enchantment spell](../spells.md). This spell is a variant of [Exhort the Risen](exhort-the-risen.md) and is similar to the spell [Command: Drop](command-drop.md) except it applies to Undead only. It allows spellcasters to order their Undead target drop their weapon

## Description

Command an Undead to drop their weapon on its turn and do nothing else.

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

`Target_MAG_Myrkulites_CommandUndead_Drop`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsLinkedSpellContainer](../technical/islinkedspellcontainer-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Weapon Dropped!

**[Weapon Dropped!](../../conditions/weapon-dropped.md)**

Duration: 1 turn

- An enemy has made you drop your weapon to the ground.

## How to learn

This spell is a variation of:<br>[Exhort the Risen](exhort-the-risen.md)
