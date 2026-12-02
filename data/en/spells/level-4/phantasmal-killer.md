---
id: phantasmal-killer
title_en: Phantasmal Killer
section: spells/level-4
source_url: https://bg3.wiki/wiki/Phantasmal_Killer
source_revision: 441495
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Illusion spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Sources of Psychic damage
- Bugs
uids:
- Target_PhantasmalKiller
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 4~40': 4d10 Psychic (Per turn)
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Phantasmal Killer

**Phantasmal Killer** is a [level 4 illusion spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to temporarily haunt a creatures mind with illusions, dealing damage, preventing movement, and imposing Disadvantage on Ability Checks and Attack Rolls.

## Description

Haunt a creature with illusions of its greatest fears. It takes 4d10 [Psychic](https://bg3.wiki/wiki/Psychic) damage per turn, cannot move, has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Checks) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 4~40**: 4d10 [Psychic](https://bg3.wiki/wiki/Psychic) (Per turn)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: 18 m (60 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcast](https://bg3.wiki/wiki/Upcast): When this spell is cast at 5th level or higher, it deals an additional 1d10 [Psychic](https://bg3.wiki/wiki/Psychic) damage per level per turn.

## Technical details

UID

`Target_PhantasmalKiller`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Phantasmal Killer

**[Phantasmal Killer](https://bg3.wiki/wiki/Phantasmal_Killer_(condition))**

Duration: 10 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity is haunted by its worst nightmares.

- It takes 4d10 [Psychic](https://bg3.wiki/wiki/Psychic) damage per turn, cannot move, and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Checks) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls).

## How to learn

Classes:

- Class level 7: [Wizard](https://bg3.wiki/wiki/Wizard) and [The Hexblade](https://bg3.wiki/wiki/The_Hexblade)

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Phantasmal Killer](https://bg3.wiki/wiki/Scroll_of_Phantasmal_Killer) to their spellbooks.

## Notes

- This ability is not affected by effects providing [Advantage](https://bg3.wiki/wiki/Advantage) or [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [saving throws](https://bg3.wiki/wiki/Saving_throws) against being [Frightened](https://bg3.wiki/wiki/Frightened), such as [Countercharm](https://bg3.wiki/wiki/Countercharm) or [Shield of the Undevout](https://bg3.wiki/wiki/Shield_of_the_Undevout).

## Bugs

- The game-internal effect that applies the damage from Phantasmal Killer lacks the [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) flag, although the spell itself has it. This means, for example, that the recurring damage does not break the [Charmed](https://bg3.wiki/wiki/Charmed) condition. One can cast Phantasmal Killer on a creature, then charm it, to keep it charmed while taking damage.
