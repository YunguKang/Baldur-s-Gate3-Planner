---
id: dread-embrace
title_en: Dread Embrace
section: features/actions
source_url: https://bg3.wiki/wiki/Dread_Embrace
source_revision: 448962
source_lastmod: '2026-11-28T13:28:23Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Bonus actions
uids:
- Target_LOW_UnholyAssassin_HoldPerson
properties:
  Cost: Bonus Action
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
---

# Dread Embrace

**Dread Embrace** is a class action used by [Mitchia](https://bg3.wiki/wiki/Mitchia) which paralyses enemies very briefly. This sets up Mitchia to unleash a guaranteed critical hit [Sneak Attack (Melee)](https://bg3.wiki/wiki/Sneak_Attack_(Melee)) on the same turn.

## Description

Hold a humanoid enemy still. They can't move, act, or react. Attacks from within 3 m (10 ft) are always [Critical Hits](https://bg3.wiki/wiki/Critical_Hit).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 9 m (30 ft)

## Technical details

UID

`Target_LOW_UnholyAssassin_HoldPerson`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Hold Person

**[Hold Person](https://bg3.wiki/wiki/Hold_Person_(condition))**

Duration: 1 turn

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity can't [Move](https://bg3.wiki/wiki/Movement_Speed) or take [Actions](https://bg3.wiki/wiki/Action), [Bonus Actions](https://bg3.wiki/wiki/Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Reaction).
- Attacks against the entity automatically succeed their [Attack Roll](https://bg3.wiki/wiki/Attack_Roll).
- Attacks against the entity are always [Critical Hits](https://bg3.wiki/wiki/Critical_Hit) if the attacker is within Range: 3 m (10 ft).
- Affected entity automatically fails all [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- At the end of each turn, the affected entity makes a [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). On a successful save, the condition is removed.

## How to learn

Used by creatures: [Mitchia](https://bg3.wiki/wiki/Mitchia)

## Notes

- If target fails the saving throw, Mitchia can immediately follow up with a devastating, guaranteed critical hit [Sneak Attack (Melee)](https://bg3.wiki/wiki/Sneak_Attack_(Melee)) dealing 12d6 [Piercing](https://bg3.wiki/wiki/Piercing) extra damage, which is further doubled due to [Aura of Murder](https://bg3.wiki/wiki/Aura_of_Murder_(passive_feature)). In total, this will deal an average of 106 [Piercing](https://bg3.wiki/wiki/Piercing) damage.
