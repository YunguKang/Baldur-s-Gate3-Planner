---
id: slow
title_en: Slow
section: spells/level-3
source_url: https://bg3.wiki/wiki/Slow
source_revision: 438312
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Bugs
uids:
- Target_Slow
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - 'Targets: 6 creatures'
  - Concentration
---

# Slow

**Slow** is a [level 3 transmutation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to reduce movement speed, Armour Class, and Dexterity Saving Throws, and also limit actions.

## Description

Alter time around up to 6 enemies to Slow them. They won't get far, they can't do much, and they're easier to hit.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: 18 m (60 ft)
  - Targets: 6 creatures
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Slow`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Slowed

**[Slowed](https://bg3.wiki/wiki/Slowed)**

Duration: 10 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.
- The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction)*[[See Notes](https://bg3.wiki/wiki/Slowed#Notes)]* or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]*

## How to learn

Classes:

- Class level 5: [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Wizard](https://bg3.wiki/wiki/Wizard), [The Great Old One](https://bg3.wiki/wiki/The_Great_Old_One), and [Knowledge Domain](https://bg3.wiki/wiki/Knowledge_Domain) (Domain Spell)
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Other ways to learn:

- Also granted to [Warlocks](https://bg3.wiki/wiki/Warlock) who choose the [Eldritch Invocation](https://bg3.wiki/wiki/Eldritch_Invocation) [Mire the Mind](https://bg3.wiki/wiki/Mire_the_Mind) at level 5+.
- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Slow](https://bg3.wiki/wiki/Scroll_of_Slow) to their spellbooks.

## Notes

- Each affected creature repeats the [Wisdom](https://bg3.wiki/wiki/Wisdom) Saving Throw at the end of their turn, ending the effect if successful.

## Bugs

- Normally, the targets of Slow must be distinct, but when upcast to level 4, *and only level 4*, targets can be selected multiple times. For example, two enemies can be targeted three times each forcing them to make three separate saving throws to avoid being slowed. This is due to the level 4 upcasted version lacking the [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)) flag.
- When cast via scroll, Slow *requires* 6 targets; as enemies cannot be selected twice, and allies are not targetable, this scroll might be difficult to use after the first round.
- See [Slowed (condition)#Bugs](https://bg3.wiki/wiki/Slowed_(condition)#Bugs).
