---
id: shield-blow
title_en: Shield Blow
section: features/actions
source_url: https://bg3.wiki/wiki/Shield_Blow
source_revision: 406487
source_lastmod: '2026-11-28T13:28:15Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell pages without how-to-learn
- Class actions
- Strength saving throws
- Reactions
- Bugs
uids:
- Target_ShieldBlow_Riposte
properties:
  Cost: Reaction
  Details:
  - STR Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Shield Blow

**Shield Blow** is a class action triggered by [Shield Bash](https://bg3.wiki/wiki/Shield_Bash) on many [Shields](https://bg3.wiki/wiki/Shields) that allows the wearer to strike back with the shield when hit by a melee attack, possibly knocking the attacker [Prone](https://bg3.wiki/wiki/Prone).

## Description

When struck by a melee attack, your attacker must succeed a Dexterity [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or fall [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Reaction](https://bg3.wiki/wiki/Resources#Reaction)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_ShieldBlow_Riposte`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

*(Information not yet added.)*

## Notes

- As the saving throw to apply [Prone](https://bg3.wiki/wiki/Prone) use the wielder's [spell save DC](https://bg3.wiki/wiki/Spell_save_DC), Shield Blow is more effective on casters than it is on martial characters.

## Bugs

- The in-game description of this ability states it requires a Dexterity saving throw, but it actually is a Strength saving throw.
