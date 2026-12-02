---
id: gale-class-action
title_en: Gale (class action)
section: features/actions
source_url: https://bg3.wiki/wiki/Gale_(class_action)
source_revision: 418780
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Bugs
- Actions that push or pull
uids:
- Zone_StrongWind_GiantEagle
properties:
  Cost: Action
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets aren''t pushed back or knocked prone.)'
  - 'AoE: 6 m (20 ft) Cone'
  - 'Pushes: 5 m (17 ft)'
  - 'Targets: All enemies in the cone'
---

# Gale (class action)

> This article is about the action used by Giant Eagles. For the origin character, see [Gale](https://bg3.wiki/wiki/Gale).

**Gale** is a [class action](https://bg3.wiki/wiki/Class_action) available to [giant eagles](https://bg3.wiki/wiki/Giant_Eagle_(creature)).

## Description

Beat your majestic wings to create a gust that knocks creatures back 5 m (17 ft) and makes them fall [Prone](https://bg3.wiki/wiki/Prone).

The target can't be pushed if it is [Large](https://bg3.wiki/wiki/Large) or [Huge](https://bg3.wiki/wiki/Huge) in size.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets aren't pushed back or knocked prone.)
  - AoE: 6 m (20 ft) Cone
  - Pushes: 5 m (17 ft)
  - Targets: All enemies in the cone

## Technical details

UID

`Zone_StrongWind_GiantEagle`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Giant Eagle](https://bg3.wiki/wiki/Giant_Eagle) and [Ancient Giant Eagle](https://bg3.wiki/wiki/Ancient_Giant_Eagle)

## Bugs

- The tooltip incorrectly states this requires a Strength save. The correct Dexterity save is listed above.
