---
id: throat-punch
title_en: Throat Punch
section: features/actions
source_url: https://bg3.wiki/wiki/Throat_Punch
source_revision: 377305
source_lastmod: '2026-11-28T13:28:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee unarmed attacks
- Actions
- Ki actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Target_LOW_BhaalCultist_ThroatPunch
properties:
  Cost: Action
  Cost on hit: Ki Point
  'Damage: 1~6 + modifiers': 1d6 + Strength or Dexterity modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - CON Save (Weapon action DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Throat Punch

**Throat Punch** is a unique weapon action used by [Strangler Luke](https://bg3.wiki/wiki/Luke). It allows him to possibly [Daze](https://bg3.wiki/wiki/Dazed), [Silence](https://bg3.wiki/wiki/Silenced), and knock an enemy [Prone](https://bg3.wiki/wiki/Prone).

## Description

Throw a ki-empowered punch to a foe's throat, wounding and possibly [Dazing](https://bg3.wiki/wiki/Dazed) them, knocking them [Prone](https://bg3.wiki/wiki/Prone), and [Silencing](https://bg3.wiki/wiki/Silenced) them.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Ki Point](https://bg3.wiki/wiki/Ki_Point)
- **Damage: 1~6 + modifiers**: 1d6 + [Strength or Dexterity modifier](https://bg3.wiki/wiki/Finesse) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_LOW_BhaalCultist_ThroatPunch`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Dazed

**[Dazed](https://bg3.wiki/wiki/Dazed)**

Duration: 1 turn

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and loses the [Dexterity](https://bg3.wiki/wiki/Dexterity) bonus to their [Armour Class](https://bg3.wiki/wiki/Armour_Class).
- Removed if an ally [Helps](https://bg3.wiki/wiki/Help) this creature.

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## Condition: Silenced

**[Silenced](https://bg3.wiki/wiki/Silenced)**

Duration: 1 turn

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))

- Creature can't speak or cast spells with a verbal component, and is immune to [Thunder](https://bg3.wiki/wiki/Thunder) damage.

## How to learn

Used by creatures: [Strangler Luke](https://bg3.wiki/wiki/Strangler_Luke)

## Notes

- This attack forces the enemy to make a single Constitution saving throw. Failing it cause all 3 conditions to be applied.

## Bugs

- The combat log tooltip for this attack incorrectly states it applies [Disarmed](https://bg3.wiki/wiki/Disarmed) instead of [Silenced](https://bg3.wiki/wiki/Silenced).
