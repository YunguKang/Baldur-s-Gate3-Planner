---
id: stunning-strike-unarmed
title_en: Stunning Strike (Unarmed)
section: features/actions
source_url: https://bg3.wiki/wiki/Stunning_Strike_(Unarmed)
source_revision: 439573
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee unarmed attacks
- Actions
- Ki actions
- Sources of Bludgeoning damage
uids:
- Target_StunningStrike_Unarmed
properties:
  Cost: Action
  Cost on hit: Ki Point
  Damage: Unarmed Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - CON Save (Weapon action DC)
  - 'Range: Normal weapon range'
---

# Stunning Strike (Unarmed)

> This article is about the version of the attack made without a weapon. For the version used with a melee weapon, see [Stunning Strike (Melee)](https://bg3.wiki/wiki/Stunning_Strike_(Melee)).

**Stunning Strike (Unarmed)** is a [Monk](https://bg3.wiki/wiki/Monk) weapon action. It allows a monk to attempt to stun a target with an unarmed strike.

## Description

Spend a [Ki Point](https://bg3.wiki/wiki/Ki_Point) to deal normal unarmed damage and possibly [Stun](https://bg3.wiki/wiki/Stunned) the target.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Ki Point](https://bg3.wiki/wiki/Ki_Point)
- **Damage**: Unarmed [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))
  - Range: Normal weapon range

## Technical details

UID

`Target_StunningStrike_Unarmed`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Stunned

**[Stunned](https://bg3.wiki/wiki/Stunned)**

Duration: 1 turn

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))

- Affected creatures cannot move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- Affected creatures automatically fail [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement), [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration), [Unshackling Strike](https://bg3.wiki/wiki/Unshackling_Strike).
- Attack Rolls against affected creatures have [Advantage](https://bg3.wiki/wiki/Advantage).
- Breaks [Concentration](https://bg3.wiki/wiki/Concentration) of target when applied

## How to learn

Classes:

- Class level 5: [Monk](https://bg3.wiki/wiki/Monk)

Used by creatures: [Orpheus](https://bg3.wiki/wiki/Orpheus)

## Notes

- The [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) for this attack is rolled against the attacker's [weapon action DC](https://bg3.wiki/wiki/Difficulty_Class#Weapon_Action_DC) given by:

- Weapon action DC = 8 + [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus) + [Strength](https://bg3.wiki/wiki/Strength) or [Dexterity](https://bg3.wiki/wiki/Dexterity) modifier

- The DC in the tooltip incorrectly shows the [Spellcasting DC](https://bg3.wiki/wiki/Difficulty_Class#Spellcasting_DC) which is determined by the [Wisdom](https://bg3.wiki/wiki/Wisdom) modifier instead.
- The range of this action is based on your equipped melee weapon. With an [Extra Reach](https://bg3.wiki/wiki/Extra_Reach) weapon, the range of the punch is extended to 2.5 m (8 ft).
