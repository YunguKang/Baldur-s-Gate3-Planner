---
id: wall-of-fire
title_en: Wall of Fire
section: spells/level-4
source_url: https://bg3.wiki/wiki/Wall_of_Fire
source_revision: 381307
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Bugs
uids:
- Wall_WallOfFire
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 5~40': 5d8 Fire
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Wall of Fire'
  - Concentration
---

# Wall of Fire

**Wall of Fire** is a [level 4 evocation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to create a long, fiery barrier, damaging anything in the area.

## Description

Create a blazing wall of fire, [Burning](https://bg3.wiki/wiki/Burning) anyone who dares stand too close. Deals [Fire](https://bg3.wiki/wiki/Fire) to anything that moves into or ends its turn in the area.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 5~40**: 5d8 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - Creates Area: Wall of Fire
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Casting this spell at a higher level deals an extra 1d8 [Fire](https://bg3.wiki/wiki/Fire) damage for each spell slot level above 4th.

## Technical details

UID

`Wall_WallOfFire`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Wall of Fire

**[Wall of Fire](https://bg3.wiki/wiki/Wall_of_Fire_(area))**Duration: 10 turnsAoE: 36 m (120 ft) Line Type: [Summoned](https://bg3.wiki/wiki/Area#Summoned) Condition: Wall of Fire **[Wall of Fire](https://bg3.wiki/wiki/Wall_of_Fire_(condition))**[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) • A blazing wall of fire that deals 5d8 [Fire](https://bg3.wiki/wiki/Fire) to anyone within 3 m (10 ft). Condition: Burning **[Burning](https://bg3.wiki/wiki/Burning)**Duration: Whilst on surface • Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## How to learn

Classes:

- Class level 7: [Druid](https://bg3.wiki/wiki/Druid), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Wizard](https://bg3.wiki/wiki/Wizard), [Light Domain](https://bg3.wiki/wiki/Light_Domain) (Domain Spell), [The Fiend](https://bg3.wiki/wiki/The_Fiend), and [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) (Desert)
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Granted by items:

- [Markoheshkir](https://bg3.wiki/wiki/Markoheshkir) (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest))

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Wall of Fire](https://bg3.wiki/wiki/Scroll_of_Wall_of_Fire) to their spellbooks.

## Notes

- This spell creates a wall from the first targeted point to the second targeted point, a distance of up to 36 m (120 ft). The wall is 3 m (10 ft) wide.
- Does not break stealth.
- The incantation for Wall of Fire is **Ira Et Dolor**, Latin for *"Anger and pain"*.

## Bugs

- The spell save DC for damage received when ending a turn inside the wall is fixed at 10.
- The upcast description does not reference fire damage, and merely states the spell deals "an additional 1d8 per level."
- Concentration is not broken when the wall duration ends after 10 turns, creating a permanent source of Concentration for [Strange Conduit Ring](https://bg3.wiki/wiki/Strange_Conduit_Ring).
- Wall of Fire actually damages creatures within 2 m (7 ft).
