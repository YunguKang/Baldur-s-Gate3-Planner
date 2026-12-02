---
id: fear
title_en: Fear
section: spells/level-3
source_url: https://bg3.wiki/wiki/Fear
source_revision: 361252
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Illusion spells
- Spells that can be transcribed
- Wisdom saving throws
- Actions
uids:
- Zone_Fear
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - WIS Save
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Cone'
  - Concentration
---

# Fear

**Fear** is a [level 3 illusion spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to terrify targets by projecting phantasmal images, forcing enemies to flee.

## Description

Hostile targets drop everything and become [Fearful](https://bg3.wiki/wiki/Fearful): they have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Check) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll).

If the target ends their turn where they can't see you, they can make another [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to shake off their fear.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: Self
  - AoE: 9 m (30 ft) Cone
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Zone_Fear`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Fearful

**[Fearful](https://bg3.wiki/wiki/Fearful)**

Duration: 2 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Check) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll).
- It must run from the source of its fear and cannot take any additional actions.
- Targets can make a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to shake off this effect if they end their turn out of sight from their source of fear.

## Condition: Weapon Dropped!

**[Weapon Dropped!](https://bg3.wiki/wiki/Weapon_Dropped!)**

Duration: 1 turn

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- An enemy has made you drop your weapon to the ground.

## How to learn

Classes:

- Class level 5: [Bard](https://bg3.wiki/wiki/Bard), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Warlock](https://bg3.wiki/wiki/Warlock), [Wizard](https://bg3.wiki/wiki/Wizard), and [Trickery Domain](https://bg3.wiki/wiki/Trickery_Domain) (Domain Spell)
- Class level 9: [Gloom Stalker](https://bg3.wiki/wiki/Gloom_Stalker)

Granted by items:

- [Servitor of the Black Hand Gloves](https://bg3.wiki/wiki/Servitor_of_the_Black_Hand_Gloves) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Fear](https://bg3.wiki/wiki/Scroll_of_Fear) to their spellbooks.

## Notes

- This spell does not target allies who are included in the area of effect.
- This spell is the only ability in the game that applies Fearful (or a variation of) but is affected by effects providing advantage or disadvantage on saving throws against being [Frightened](https://bg3.wiki/wiki/Frightened), such as [Countercharm](https://bg3.wiki/wiki/Countercharm) or [Shield of the Undevout](https://bg3.wiki/wiki/Shield_of_the_Undevout).
  - While the initial saving throw to apply Fearful is affected by these effects, the saving throw that occurs each turn to remove Fearful is not.
