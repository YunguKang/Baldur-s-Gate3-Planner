---
id: flesh-to-stone
title_en: Flesh to Stone
section: spells/level-6
source_url: https://bg3.wiki/wiki/Flesh_to_Stone
source_revision: 442886
source_lastmod: '2026-11-28T13:24:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Transmutation spells
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Bugs
uids:
- Target_FleshToStone
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - CON Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Flesh to Stone

> See also: [Flesh to Gold](https://bg3.wiki/wiki/Flesh_to_Gold)

**Flesh to Stone** is a [level 6 transmutation spell](https://bg3.wiki/wiki/Spells). It allows the caster to Atrophy a foe, [Restraining](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_1) them until they temporarily turn to stone.

## Description

Atrophy a foe, [Restraining](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_1) them until they temporarily turn to stone.

The target will [Petrify](https://bg3.wiki/wiki/Petrified) if it does not succeed its [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) within 3 turns.*[See Notes]*

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 6 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 18 m (60 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_FleshToStone`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Flesh to Stone: Restrained Stage 1

**[Flesh to Stone: Restrained Stage 1](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_1)**

Duration: 3 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity cannot move as its body begins to petrify over the course of 3 turns.
- [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) against it have [Advantage](https://bg3.wiki/wiki/Advantage), while the entity's Attack Rolls and Dexterity [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) have [Disadvantage](https://bg3.wiki/wiki/Disadvantage).

## How to learn

Classes:

- Class level 11: [Wizard](https://bg3.wiki/wiki/Wizard) and [Warlock](https://bg3.wiki/wiki/Warlock)

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 6 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Flesh to Stone](https://bg3.wiki/wiki/Scroll_of_Flesh_to_Stone) to their spellbooks.

## Notes

- The target must fail *four* [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) in total in order to turn to stone. Each turn the target fails a saving throw, it progresses to a new stage of the **Flesh to Stone** debuff, all of which are identical in effect to [Restrained](https://bg3.wiki/wiki/Restrained):
  - **[Flesh to Stone: Restrained Stage 1](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_1):** Affected entity cannot move as its body begins to petrify over the course of 3 turns.
  - **[Flesh to Stone: Restrained Stage 2](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_2):** Affected entity cannot move as its body progresses toward petrification.
  - **[Flesh to Stone: Restrained Stage 3](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_3):** Affected entity cannot move as its body enters the final bone-stiffening stages of petrification.
  - On the fourth turn, the target becomes [Petrified](https://bg3.wiki/wiki/Petrified).
- This spell can be cast on a creature without provoking hostilities during the four petrification saving throws. However, once the creature has turned to stone or succeeded a saving throw, its nearby allies turn hostile and / or a guard response is provoked.

## Bugs

- Despite the description stating the effect is 'temporary,' petrification from this spell is indeed permanent until the target is cured by [Basilisk Oil](https://bg3.wiki/wiki/Basilisk_Oil) or a spell such as [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration).
- Through use of a `khn` function named `HasFleshToSToneCheck()`, **Flesh to Stone** and [Flesh to Gold](https://bg3.wiki/wiki/Flesh_to_Gold) should not be castable on a target which is already afflicted with either of these two spells. However, this function only includes checks for the Flesh to Stone conditions, and as such Flesh to Stone can be cast on a creature already afflicted with Flesh to Gold.
