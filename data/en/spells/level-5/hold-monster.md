---
id: hold-monster
title_en: Hold Monster
section: spells/level-5
source_url: https://bg3.wiki/wiki/Hold_Monster
source_revision: 393908
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Bugs
uids:
- Target_HoldMonster
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Hold Monster

**Hold Monster** is a [level 5 enchantment spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to Paralyse a creature, preventing them from acting and making them vulnerable to attacks.

## Description

[Paralyse](https://bg3.wiki/wiki/Hold_Monster_(condition)) a creature. It can't [move](https://bg3.wiki/wiki/Movement_Speed), [act](https://bg3.wiki/wiki/Action), or [react](https://bg3.wiki/wiki/Reactions). Attacks from within 3 m (10 ft) are always [critical hits](https://bg3.wiki/wiki/Critical_hit).

No effect on undead.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: 18 m (60 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Affects an additional target for each spell slot level above 5th.

## Technical details

UID

`Target_HoldMonster`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Hold Monster

**[Hold Monster](https://bg3.wiki/wiki/Hold_Monster_(condition))**

Duration: 10 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity can't [Move](https://bg3.wiki/wiki/Movement_Speed) or take [Actions](https://bg3.wiki/wiki/Action), [Bonus Actions](https://bg3.wiki/wiki/Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Reaction).
- Attacks against the entity have [Advantage](https://bg3.wiki/wiki/Advantage).
- Attacks against the entity are always [Critical Hits](https://bg3.wiki/wiki/Critical_Hit) if the attacker is within 3 m (10 ft).
- Affected entity automatically fails all [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- At the end of each turn, the affected entity makes a [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). On a successful save, the condition is removed.

## How to learn

Classes:

- Class level 9: [Bard](https://bg3.wiki/wiki/Bard), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Warlock](https://bg3.wiki/wiki/Warlock), [Wizard](https://bg3.wiki/wiki/Wizard), and [War Domain](https://bg3.wiki/wiki/War_Domain) (Domain Spell)

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Hold Monster](https://bg3.wiki/wiki/Scroll_of_Hold_Monster) to their spellbooks.

## Bugs

- Upcast versions of this spell gain the ability to target multiple creatures, but as the spell lacks the SpellFlag `IgnorePreviouslyPickedEntities` the same creature can be selected multiple times, requiring a saving throw for each time they are selected.
