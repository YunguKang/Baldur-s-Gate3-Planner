---
id: hold-person
title_en: Hold Person
section: spells/level-2
source_url: https://bg3.wiki/wiki/Hold_Person
source_revision: 429155
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
uids:
- Target_HoldPerson
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Hold Person

> For the equivalent [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) Monk spell, see [Clench of the North Wind](https://bg3.wiki/wiki/Clench_of_the_North_Wind).

**Hold Person** is a [level 2 enchantment spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to hold a target [humanoid](https://bg3.wiki/wiki/Humanoid) in place. The affected creature is unable to move or act and is more susceptible to attacks.

## Description

Hold a humanoid enemy still. They can't move, act, or react. Attacks from within 3 m (10 ft) are always [Critical Hits](https://bg3.wiki/wiki/Critical_Hit).

At the end of each turn, the affected creature can make a [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to end this condition.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: 18 m (60 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Affects an additional target for each spell slot level above 2nd.

## Technical details

UID

`Target_HoldPerson`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Hold Person

**[Hold Person](https://bg3.wiki/wiki/Hold_Person_(condition))**

Duration: 10 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity can't [Move](https://bg3.wiki/wiki/Movement_Speed) or take [Actions](https://bg3.wiki/wiki/Action), [Bonus Actions](https://bg3.wiki/wiki/Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Reaction).
- Attacks against the entity automatically succeed their [Attack Roll](https://bg3.wiki/wiki/Attack_Roll).
- Attacks against the entity are always [Critical Hits](https://bg3.wiki/wiki/Critical_Hit) if the attacker is within Range: 3 m (10 ft).
- Affected entity automatically fails all [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- At the end of each turn, the affected entity makes a [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). On a successful save, the condition is removed.

## How to learn

Classes:

- Class level 3: [Bard](https://bg3.wiki/wiki/Bard), [Cleric](https://bg3.wiki/wiki/Cleric), [Druid](https://bg3.wiki/wiki/Druid), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Warlock](https://bg3.wiki/wiki/Warlock), [Wizard](https://bg3.wiki/wiki/Wizard), and [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) (Arctic and Forest)
- Class level 5: [Oath of Vengeance](https://bg3.wiki/wiki/Oath_of_Vengeance)
- Class level 7: [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster)
- Class level 8: [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

Granted by items:

- [Stillmaker](https://bg3.wiki/wiki/Stillmaker) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Hold Person](https://bg3.wiki/wiki/Scroll_of_Hold_Person) to their spellbooks.

## Notes

- Hold Person has two incantations: *Ad Lapidē*, Latin for "To stone", and *Non Moverē*, the Latin command "Don't move!"
