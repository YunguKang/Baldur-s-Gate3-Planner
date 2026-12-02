---
id: blindness
title_en: Blindness
section: spells/level-2
source_url: https://bg3.wiki/wiki/Blindness
source_revision: 431666
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Bugs
uids:
- Target_Blindness
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - CON Save
  - 'Range: 18 m (60 ft)'
---

# Blindness

**Blindness** is a [level 2 necromancy spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to magically [Blind](https://bg3.wiki/wiki/Blindness_(condition)) a targeted hostile creature.

## Description

[Blind](https://bg3.wiki/wiki/Blindness_(condition)) a creature. [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) against it have [Advantage](https://bg3.wiki/wiki/Advantage) and the foe attacks with [Disadvantage](https://bg3.wiki/wiki/Disadvantage).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: 18 m (60 ft)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Affects an additional target for each spell slot level above 2nd.

## Technical details

UID

`Target_Blindness`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Blindness

**[Blindness](https://bg3.wiki/wiki/Blindness_(condition))**

Duration: 10 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](https://bg3.wiki/wiki/Advantage).
- At the end of each turn, the affected creature rolls a [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) against the [Spell Save DC](https://bg3.wiki/wiki/Spell_Save_DC) of the caster. If successful, the condition is removed.

## How to learn

Classes:

- Class level 3: [Bard](https://bg3.wiki/wiki/Bard), [Cleric](https://bg3.wiki/wiki/Cleric), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Wizard](https://bg3.wiki/wiki/Wizard), [The Fiend](https://bg3.wiki/wiki/The_Fiend), [Circle of the Spores](https://bg3.wiki/wiki/Circle_of_the_Spores) (Circle Spell), and [Death Domain](https://bg3.wiki/wiki/Death_Domain) (Domain Spell)
- Class level 8: [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster) and [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Blindness](https://bg3.wiki/wiki/Scroll_of_Blindness) to their spellbooks.

## Notes

- See also [Blind Immunity](https://bg3.wiki/wiki/Blind_Immunity).
- Blindness is one of a relatively small number of spells that can apply a disabling effect without requiring [Concentration](https://bg3.wiki/wiki/Concentration) be maintained.
- The incantation for Blindness is *Caeco Te*, Latin for "I blind you".

## Bugs

- Upcast versions of this spell gain the ability to target multiple creatures, but as the spell lacks the SpellFlag `IgnorePreviouslyPickedEntities` the same creature can be selected multiple times, requiring a saving throw for each time they are selected.
- The in-game tooltip incorrectly links the word 'Blind' to the [Blinded](https://bg3.wiki/wiki/Blinded) condition.
