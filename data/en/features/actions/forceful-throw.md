---
id: forceful-throw
title_en: Forceful Throw
section: features/actions
source_url: https://bg3.wiki/wiki/Forceful_Throw
source_revision: 355926
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Bludgeoning damage
uids:
- Throw_LOW_Poltergeist_Telekinesis
- Throw_LOW_Poltergeist_Telekinesis_Combat
properties:
  Cost: Action
  'Damage: 1~10': 1d10 Bludgeoning
  Details:
  - DEX Save (DC 15)
  - 'Range: 18 m (60 ft)'
  - 'AoE: 1 m (3 ft) Radius'
---

# Forceful Throw

**Forceful Throw** is a class action used by [Poltergeists](https://bg3.wiki/wiki/Poltergeist) to throw objects at the players.

## Description

Throw an item at a creature, wounding it and possibly knocking it [Prone](https://bg3.wiki/wiki/Prone).

Heavier items deal more damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~10**: 1d10 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 15)
  - Range: 18 m (60 ft)
  - AoE: 1 m (3 ft) Radius

## Technical details

UIDs

`Throw_LOW_Poltergeist_Telekinesis`

`Throw_LOW_Poltergeist_Telekinesis_Combat`

Spell flags

AbortOnSecondarySpellRollFail, [AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), CombatLogSetSingleLineRoll, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), InventorySelection, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws)

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Poltergeist](https://bg3.wiki/wiki/Poltergeist)

## Notes

- The damage goes up to 2d10 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) for medium size objects and 3d10 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) for heavier objects.
- This action is explicitly coded to exclude [Oskar Fevras](https://bg3.wiki/wiki/Oskar_Fevras) and [Lady Jannath](https://bg3.wiki/wiki/Fireliia_Jannath) as valid targets.
