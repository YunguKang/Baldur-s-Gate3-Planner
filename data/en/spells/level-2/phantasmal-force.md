---
id: phantasmal-force
title_en: Phantasmal Force
section: spells/level-2
source_url: https://bg3.wiki/wiki/Phantasmal_Force
source_revision: 404047
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Illusion spells
- Intelligence saving throws
- Actions
uids:
- Target_PhantasmalForce
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - INT Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Phantasmal Force

**Phantasmal Force** is a [level 2 illusion spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to flood a target creature's mind with an illusion of the last thing that attacked it, dealing 1d6 [Psychic](https://bg3.wiki/wiki/Psychic) damage per turn, changing to the last type of damage inflicted upon the target.

## Description

Deal damage to a creature each turn. At the start of its turn, it takes [Psychic](https://bg3.wiki/wiki/Psychic) damage. Each subsequent time it takes damage, the damage type of Phantasmal Force changes to match that damage type.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - [INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: 18 m (60 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_PhantasmalForce`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Phantasmal Force

**[Phantasmal Force](https://bg3.wiki/wiki/Phantasmal_Force_(condition))**

Duration: 10 turns

[INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

Haunted by an echo of the last thing that attacked them.

- Takes 1d6 [Psychic](https://bg3.wiki/wiki/Psychic) damage each turn.
- When the target takes damage from another source, Phantasmal Force changes to that damage type.
- At the end of each turn, the target makes an [Intelligence](https://bg3.wiki/wiki/Intelligence) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). On a success, the condition ends.

## How to learn

Classes:

- Class level 3: [Bard](https://bg3.wiki/wiki/Bard), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Wizard](https://bg3.wiki/wiki/Wizard), [The Great Old One](https://bg3.wiki/wiki/The_Great_Old_One), and [The Archfey](https://bg3.wiki/wiki/The_Archfey)
- Class level 7: [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster)
- Class level 8: [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks. [Scroll of Phantasmal Force](https://bg3.wiki/wiki/Scroll_of_Phantasmal_Force) is unobtainable without third party tools.

## Notes

- The individual Phantasmal Force damage conditions all share the same `StackID` with each other, meaning only one may be active on a character at a time. Due to the way the passive is written, this causes a priority effect where the conditions follow this order of priority (with the earlier conditions taking priority over later conditions):
  - Slashing > Piercing > Bludgeoning > Acid > Thunder > Necrotic > Fire > Lightning > Cold > Psychic > Poison > Radiant > Force
    - For example, if a character casts [Ice Knife](https://bg3.wiki/wiki/Ice_Knife), which deals both Piercing and Cold damage, on a target that is affected by Phantasmal Force, the enemy will be left with Phantasmal Force: Piercing.
