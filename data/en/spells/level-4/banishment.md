---
id: banishment
title_en: Banishment
section: spells/level-4
source_url: https://bg3.wiki/wiki/Banishment
source_revision: 363558
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Charisma saving throws
- Actions
- Bugs
uids:
- Target_Banishment
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - CHA Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Banishment

**Banishment** is a [level 4 abjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to temporarily send a target to another plane of existence.

## Description

Temporarily [Banish](https://bg3.wiki/wiki/Banished) your target to another plane of existence.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - [CHA](https://bg3.wiki/wiki/Charisma) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: 18 m (60 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Affect an additional target per level.

## Technical details

UID

`Target_Banishment`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Banished

**[Banished](https://bg3.wiki/wiki/Banished)**

Duration: 2 turns

[CHA](https://bg3.wiki/wiki/Charisma) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Banished from this plane of existence.
- Can't be targeted.
- Can't move or take [Actions](https://bg3.wiki/wiki/Action), [Bonus Actions](https://bg3.wiki/wiki/Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Reaction)

## How to learn

Classes:

- Class level 7: [Cleric](https://bg3.wiki/wiki/Cleric), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Warlock](https://bg3.wiki/wiki/Warlock), and [Wizard](https://bg3.wiki/wiki/Wizard)
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Banishment](https://bg3.wiki/wiki/Scroll_of_Banishment) to their spellbooks.

## Notes

- The incantation for Banishment is **Expellum Te**, Latin for *"I will expel you"* or **Iacto Te**, Latin for *"I throw/toss you"*.

## Bugs

- Upcast versions of this spell gain the ability to target multiple creatures, but as the spell lacks the SpellFlag `IgnorePreviouslyPickedEntities` the same creature can be selected multiple times, requiring a saving throw for each time they were selected.
