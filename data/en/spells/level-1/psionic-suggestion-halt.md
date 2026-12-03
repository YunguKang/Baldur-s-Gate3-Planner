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

**Psionic Suggestion: Halt** is a [level 1 enchantment spell](https://bg3.wiki/wiki/Spells). This spell allows spellcasters to order their target to temporarily fall Prone and do nothing else. It cannot be learned by party members.

## Description

Command a creature to fall [Prone](https://bg3.wiki/wiki/Prone) on its turn and do nothing else.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: 18 m (60 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_END_Daisy_Command_Halt`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Command: Grovel

**[Command: Grovel](https://bg3.wiki/wiki/Command:_Grovel_(condition))**

Duration: 1 turn

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a grovelling creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.

## How to learn

Used by creatures: [Dream Guardian](https://bg3.wiki/wiki/Dream_Guardian)

## Bugs

- This spell appears to wrongly copy [Command: Grovel](https://bg3.wiki/wiki/Command:_Grovel) instead of [Command: Halt](https://bg3.wiki/wiki/Command:_Halt).
