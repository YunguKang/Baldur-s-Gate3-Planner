---
id: clench-of-the-north-wind
title_en: Clench of the North Wind
section: features/actions
source_url: https://bg3.wiki/wiki/Clench_of_the_North_Wind
source_revision: 374434
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Ki actions
- Bugs
uids:
- Target_HoldPerson_Monk
properties:
  Cost: Action + 3 Ki Points
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Clench of the North Wind

**Clench of the North Wind** is an action that allows a [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) monk to cast their equivalent of [Hold Person](https://bg3.wiki/wiki/Hold_Person) by expending [Ki Points](https://bg3.wiki/wiki/Ki_Point) instead of spell slots.

## Description

Hold a [humanoid](https://bg3.wiki/wiki/Humanoid) enemy still. They can't move, act or react. Attacks from within 3 m (10 ft) are always [critical hits](https://bg3.wiki/wiki/Critical_hit).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + 3 [Ki Points](https://bg3.wiki/wiki/Ki_Point)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: 18 m (60 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

At level 9, hold up to 2 humanoids.

## Technical details

UID

`Target_HoldPerson_Monk`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Hold Person

**[Hold Person](https://bg3.wiki/wiki/Hold_Person_(condition))**

Duration: 10 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity can't [Move](https://bg3.wiki/wiki/Movement_Speed) or take [Actions](https://bg3.wiki/wiki/Action), [Bonus Actions](https://bg3.wiki/wiki/Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Reaction).
- Attacks against the entity automatically succeed their [Attack Roll](https://bg3.wiki/wiki/Attack_Roll).
- Attacks against the entity are always [Critical Hits](https://bg3.wiki/wiki/Critical_Hit) if the attacker is within Range: 3 m (10 ft).
- Affected entity automatically fails all [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- At the end of each turn, the affected entity makes a [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). On a successful save, the condition is removed.

## How to learn

Classes:

- Class level 6: [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements)

## Notes

- Unlike with an upcast [Hold Person](https://bg3.wiki/wiki/Hold_Person), the targets of a level 9 Clench of the North Wind do not need to be distinct. This means a single target can be chosen twice, forcing it to make two initial saves. However, on subsequent turns, it will only need to succeed one saving throw to remove the [Hold Person](https://bg3.wiki/wiki/Hold_Person_(condition)) effect since multiple instances of this effect do not stack.

## Bugs

- Unlike other Way of the Four Elements actions, this still retains its `HasVerbalComponent` SpellFlag from its parent spell Hold Person and thus cannot be used while [Silenced](https://bg3.wiki/wiki/Silenced).
