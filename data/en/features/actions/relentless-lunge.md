---
id: relentless-lunge
title_en: Relentless Lunge
section: features/actions
source_url: https://bg3.wiki/wiki/Relentless_Lunge
source_revision: 316619
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Movement-expending actions
- Sources of Bludgeoning damage
- Bugs
- Slayer actions
uids:
- Projectile_TerrifyingLunge_Slayer
- Projectile_TerrifyingLunge_Slayer_10
properties:
  Cost: Bonus Action + 3 m (10 ft) Movement Speed
  'Damage: 2~12 + modifiers': 2d6 + Strength modifier Bludgeoning
  Details:
  - STR Save (Spell save DC)
  - 'Range: Jump range'
  - 'AoE: 5 m (17 ft) Radius'
  - 'Recharge: Per turn'
---

# Relentless Lunge

**Relentless Lunge** is a special class action available only to the [Slayer](https://bg3.wiki/wiki/Slayer). It allows the Slayer to leap through the air, crushing its foes where it lands.

## Description

Leap sinuously and smash into your foes, possibly knocking them [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + 3 m (10 ft) [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed)
- **Damage: 2~12 + modifiers**: 2d6 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: [Jump](https://bg3.wiki/wiki/Jump) range
  - AoE: 5 m (17 ft) Radius
  - Recharge: Per turn

## At higher levels

At level 10, the damage becomes 4d6 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)

## Technical details

UIDs

`Projectile_TerrifyingLunge_Slayer`

Base version which deals 2d6 damage

`Projectile_TerrifyingLunge_Slayer_10`

Level 10 upgrade which deals 4d6 damage

Spell flags

[IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsJump](https://bg3.wiki/wiki/IsJump_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Slayer](https://bg3.wiki/wiki/Slayer)

## Notes

- The range is equal to the normal [Jump](https://bg3.wiki/wiki/Jump) and all modifiers that apply to jump range apply to the range of this attack as well. Before level 10, the range is 9.5 m (32 ft) (due to the Slayer's Strength modifier of +5). After level 10, the range increases to 11.5 m (38 ft) (due to the Slayer's Strength modifier of +7).
- As of Patch 6, this attack can now break [Sanctuary](https://bg3.wiki/wiki/Sanctuary_(condition)).

## Bugs

- The [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) of the Slayer's actions uses the [spellcasting ability](https://bg3.wiki/wiki/Spells#Spellcasting_ability) of the last class you took a *first* level in, but with the Slayer's ability scores. This results in a very low DC due to the Slayer's low mental ability scores. In particular, Fighters, Rogues, Wizards, Clerics, Druids, Monks, and Rangers have a +0 spellcasting modifier from Intelligence or Wisdom in Slayer form, while Barbarians, Bards, Paladins, Sorcerers, and Warlocks have a -1 spellcasting modifier from Charisma while in Slayer form.

- `AreaRadius` is incorrectly set at 18 m (60 ft), causing the appearance that the area of effect radius is much larger than it actually is.
