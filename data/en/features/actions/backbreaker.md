---
id: backbreaker
title_en: Backbreaker
section: features/actions
source_url: https://bg3.wiki/wiki/Backbreaker
source_revision: 373567
source_lastmod: '2026-11-28T13:23:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Strength saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Target_PostureBreaker
properties:
  Cost: Action
  'Damage: 1~4 + modifiers': 1d4 + Strength or Dexterity modifier Bludgeoning
  Details:
  - Melee Weapon Attack Roll
  - 'STR Save (Weapon action DC) (On Save: Targets aren''t knocked prone.)'
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
---

# Backbreaker

**Backbreaker** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](https://bg3.wiki/wiki/Proficient) in and wielding a [maul](https://bg3.wiki/wiki/Mauls) or [warhammer](https://bg3.wiki/wiki/Warhammers) in their main hand.

## Description

Put extra force behind your strike to possibly knock your enemy [Prone](https://bg3.wiki/wiki/Prone).

The target can't be Huge in size.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~4 + modifiers**: 1d4 + [Strength or Dexterity modifier](https://bg3.wiki/wiki/Finesse) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC)) (On Save: Targets aren't knocked prone.)
  - Range: Normal weapon range
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UID

`Target_PostureBreaker`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Granted by wielding the following weapon types with [proficiency](https://bg3.wiki/wiki/Proficiency):

- [Mauls](https://bg3.wiki/wiki/Mauls)
- [Warhammers](https://bg3.wiki/wiki/Warhammers)

## Bugs

- This attack may only target characters that are [Large](https://bg3.wiki/wiki/Large) size or smaller, and is missing the related tooltip warning found on similar attacks, such as [Trip Attack (Melee)](https://bg3.wiki/wiki/Trip_Attack_(Melee)).
