---
id: enraged-throw
title_en: Enraged Throw
section: features/actions
source_url: https://bg3.wiki/wiki/Enraged_Throw
source_revision: 391871
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Throw_FrenziedThrow
properties:
  Cost: Bonus Action
  Damage: Normal weapon damage
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
---

# Enraged Throw

**Enraged Throw** is a [Berserker](https://bg3.wiki/wiki/Berserker) [barbarian](https://bg3.wiki/wiki/Barbarian) bonus action. This ability allows the Berserker to make a ranged attack using nearby items or creatures.

## Description

Pick up an item or creature and throw it at a target, dealing additional damage and knocking it [Prone](https://bg3.wiki/wiki/Prone).

Your [Strength](https://bg3.wiki/wiki/Strength) affects the additional damage and how much weight you can throw. Heavier items deal more damage.

The damage of weapons with the [Thrown](https://bg3.wiki/wiki/Thrown) property is the same as the weapon's melee damage.

You also deal additional damage based on your [Strength](https://bg3.wiki/wiki/Strength).

Available only when [Frenzied](https://bg3.wiki/wiki/Frenzied).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage**: Normal weapon damage
- **Details**
  - [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 18 m (60 ft)

AoE: 1.5 m (5 ft) Radius (To pick up objects or creatures)

## Technical details

UID

`Throw_FrenziedThrow`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), CombatLogSetSingleLineRoll, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), InventorySelection, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 3: [Berserker](https://bg3.wiki/wiki/Berserker)

Used by creatures: [Abby](https://bg3.wiki/wiki/Abby), [Bombasto](https://bg3.wiki/wiki/Bombasto), [Gleeful Clong](https://bg3.wiki/wiki/Gleeful_Clong), [Inku Neza](https://bg3.wiki/wiki/Inku_Neza), and [Lord Jannath's Bodyguard](https://bg3.wiki/wiki/Lord_Jannath%27s_Bodyguard)

## Notes

- There is no saving throw to avoid the [Prone](https://bg3.wiki/wiki/Prone) effect from this attack.
- This ability synergizes well with [sources of additional bonus actions](https://bg3.wiki/wiki/List_of_sources_of_additional_resources#Bonus_actions).
- Unless otherwise noted, the notes from [Throw](https://bg3.wiki/wiki/Throw) apply to enraged throw as well.

## Bugs

- Unlike with an ordinary [Throw](https://bg3.wiki/wiki/Throw), throwing [Boo](https://bg3.wiki/wiki/Boo) with enraged throw will not [Blind](https://bg3.wiki/wiki/Blinded) the target.
