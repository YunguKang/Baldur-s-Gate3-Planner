---
id: greater-invisibility
title_en: Greater Invisibility
section: spells/level-4
source_url: https://bg3.wiki/wiki/Greater_Invisibility
source_revision: 387810
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Illusion spells
- Spells that can be transcribed
- Actions
uids:
- Target_Invisibility_Greater
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - 'Range: 1.5 m (5 ft)'
  - Concentration
---

# Greater Invisibility

**Greater Invisibility** is a [level 4 illusion spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to provide a more resilient form of [Invisibility](https://bg3.wiki/wiki/Invisibility_(spell)) for their allies.

## Description

Turn a creature Invisible. Attacks against it have [Disadvantage](https://bg3.wiki/wiki/Disadvantage). It attacks with [Advantage](https://bg3.wiki/wiki/Advantage).

Invisibility breaks when you fail increasingly harder [Stealth](https://bg3.wiki/wiki/Stealth) [Checks](https://bg3.wiki/wiki/Ability_check) on attacking, casting spells, or interacting with items.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - Range: 1.5 m (5 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Invisibility_Greater`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Greater Invisibility

**[Greater Invisibility](https://bg3.wiki/wiki/Greater_Invisibility_(condition))**

Duration: 10 turns

- Entity has [Advantage](https://bg3.wiki/wiki/Advantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). Attack Rolls against it have [Disadvantage](https://bg3.wiki/wiki/Disadvantage)
- When interacting with items, casting spells, or attacking, the entity needs to succeed on a [Stealth](https://bg3.wiki/wiki/Stealth) [Check](https://bg3.wiki/wiki/Ability_Check) to maintain Invisibility. The Check becomes harder with each successful attempt.

## How to learn

Classes:

- Class level 7: [Bard](https://bg3.wiki/wiki/Bard), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Wizard](https://bg3.wiki/wiki/Wizard), [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) (Underdark), [The Archfey](https://bg3.wiki/wiki/The_Archfey), and [The Hexblade](https://bg3.wiki/wiki/The_Hexblade)

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Greater Invisibility](https://bg3.wiki/wiki/Scroll_of_Greater_Invisibility) to their spellbooks.

## Notes

- The [Stealth](https://bg3.wiki/wiki/Stealth) check [Difficulty Class](https://bg3.wiki/wiki/Difficulty_Class) for this spell starts at 15 and increases with the number of successes, with the exact scaling determined by difficulty:
  - Outside of [Honour](https://bg3.wiki/wiki/Honour) mode, the DC scales *linearly*: DC=15+(number of previous successful Stealth checks)
  - In Honour mode, the DC scales *quadratically*: DC=15+(number of previous successful Stealth checks)2
- Actions with the [Invisible](https://bg3.wiki/wiki/Invisible_(spell_flag)) flag can be performed without this Stealth check. They also do not increase the Stealth check DC of subsequent actions.
- A hidden character who is out of combat can cast this spell on allies in combat without expending their action in this combat. While casting the spell is likely to render the caster unstealthed and add them into the initiative order, the caster still has their action in combat.[*verify*]
