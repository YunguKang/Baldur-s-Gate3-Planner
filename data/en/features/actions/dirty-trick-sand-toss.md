---
id: dirty-trick-sand-toss
title_en: 'Dirty Trick: Sand Toss'
section: features/actions
source_url: https://bg3.wiki/wiki/Dirty_Trick:_Sand_Toss
source_revision: 447191
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Melee weapon attacks
- Bonus actions
- Sources of Bludgeoning damage
- Bugs
- Patch 8 content
uids:
- Target_DirtyTrick_Blind
properties:
  Cost: Bonus Action
  'Damage: 1~6': 1d6 Bludgeoning
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Dirty Trick: Sand Toss

**Dirty Trick: Sand Toss** is a class action available to [Swashbuckler](https://bg3.wiki/wiki/Swashbuckler) rogues.

## Description

Toss a handful of sand at your enemy and possibly [Blind](https://bg3.wiki/wiki/Blinded) them.

Gain [Advantage](https://bg3.wiki/wiki/Advantage) on your next attack.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage: 1~6**: 1d6 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_DirtyTrick_Blind`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Blinded

**[Blinded](https://bg3.wiki/wiki/Blinded)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](https://bg3.wiki/wiki/Advantage).

## Condition: Dirty Advantage

**[Dirty Advantage](https://bg3.wiki/wiki/Dirty_Advantage)**

Duration: 2 turns

- Gain [Advantage](https://bg3.wiki/wiki/Advantage) on your next attack.

## How to learn

Classes:

- Class level 4: [Swashbuckler](https://bg3.wiki/wiki/Swashbuckler)

## Notes

- The [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) for this action is calculated with [Dexterity](https://bg3.wiki/wiki/Dexterity). Despite using a physical ability score, it does not use [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC) so it still benefits from [anything that improves spell save DC](https://bg3.wiki/wiki/List_of_sources_that_affect_Spell_Save_DC).
- Unlike [Dirty Trick: Flick o' the Wrist](https://bg3.wiki/wiki/Dirty_Trick:_Flick_o%27_the_Wrist), Sand Toss does not require a [Finesse](https://bg3.wiki/wiki/Finesse) weapon.
  - The attack roll for this action uses the same ability modifier as the main hand weapon, such as dexterity for finesse weapons, strength for unarmed or standard weapons, and charisma for warlock pact weapons.
- Despite not dealing weapon damage, this action does trigger melee on-hit passives, but no [weapon functors](https://bg3.wiki/wiki/List_of_weapons_with_weapon_functors).

## Bugs

- When used with a ranged weapon currently active, the [attack roll](https://bg3.wiki/wiki/Attack_roll) uses the [strength](https://bg3.wiki/wiki/Strength) modifier.
- Since this action makes a melee weapon attack roll, it receives -5 penalty from [Great Weapon Master: All In](https://bg3.wiki/wiki/Great_Weapon_Master:_All_In) but its damage does not increase by 10 when wielding [Two-Handed](https://bg3.wiki/wiki/Two-Handed) and [Versatile](https://bg3.wiki/wiki/Versatile) (no shield) weapons.
