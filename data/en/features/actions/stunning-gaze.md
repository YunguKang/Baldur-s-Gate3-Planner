---
id: stunning-gaze
title_en: Stunning Gaze
section: features/actions
source_url: https://bg3.wiki/wiki/Stunning_Gaze
source_revision: 423669
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Bonus actions
- Bugs
uids:
- Target_StunningGaze_DeathsHead
- Target_StunningGaze_DeathsHead_Hardcore
- Target_END_AllyAbilities_StunningGaze
properties:
  Cost: Bonus Action
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'Targets: 1 creature not recently affected by Stunning Gaze'
  - 'Recharge: Per turn'
  - Concentration
  - 'Duration: 1 turn'
---

# Stunning Gaze

**Stunning Gaze** is a bonus action used by some [Bhaalists](https://bg3.wiki/wiki/Bhaal) which stuns a target. It can also be acquired by [The Dark Urge](https://bg3.wiki/wiki/The_Dark_Urge) from [A Most Bloody Inheritance](https://bg3.wiki/wiki/A_Most_Bloody_Inheritance).

## Description

Targets one creature it can see within 18 m (60 ft). The target must succeed a [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or be [Stunned](https://bg3.wiki/wiki/Stunned) until the end of its next turn.

**Tactician difficulty:** This action does not require [concentration](https://bg3.wiki/wiki/Concentration).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 18 m (60 ft)
  - Targets: 1 creature not recently affected by Stunning Gaze
  - Recharge: Per turn
  - [Concentration](https://bg3.wiki/wiki/Concentration)
  - Duration: 1 turn

## Technical details

UIDs

`Target_StunningGaze_DeathsHead`

Normal NPC version

`Target_StunningGaze_DeathsHead_Hardcore`

Tactician version that removes the concentration

`Target_END_AllyAbilities_StunningGaze`

Dark Urge version with once per short rest limit

Spell flags

[IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Stunned

**[Stunned](https://bg3.wiki/wiki/Stunned)**

Duration: 1 turn

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected creatures cannot move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- Affected creatures automatically fail [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement), [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration), [Unshackling Strike](https://bg3.wiki/wiki/Unshackling_Strike).
- Attack Rolls against affected creatures have [Advantage](https://bg3.wiki/wiki/Advantage).
- Breaks [Concentration](https://bg3.wiki/wiki/Concentration) of target when applied

## How to learn

Used by creatures: [Death's Head of Bhaal](https://bg3.wiki/wiki/Death%27s_Head_of_Bhaal)

Other ways to learn:<br>Granted by having the [A Most Bloody Inheritance](https://bg3.wiki/wiki/A_Most_Bloody_Inheritance) condition.

## Notes

- The version that can be acquired by [The Dark Urge](https://bg3.wiki/wiki/The_Dark_Urge) is limited to once per [short rest](https://bg3.wiki/wiki/Short_rest).
- A creature cannot be affected by Stunning Gaze for multiple turns in a row. When the stun is applied, it is also given a two turn grace period during which it cannot be targeted by Stunning Gaze again.

## Bugs

- The [Stunned](https://bg3.wiki/wiki/Stunned) condition applied by this action is technically distinct from the normal version of the condition. As such, [Helm of Balduran](https://bg3.wiki/wiki/Helm_of_Balduran) does not grant immunity to Stunning Gaze.
