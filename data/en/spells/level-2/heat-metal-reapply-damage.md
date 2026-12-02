---
id: heat-metal-reapply-damage
title_en: 'Heat Metal: Reapply Damage'
section: spells/level-2
source_url: https://bg3.wiki/wiki/Heat_Metal:_Reapply_Damage
source_revision: 428671
source_lastmod: '2026-11-28T13:26:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Constitution saving throws
- Bonus actions
- Sources of Fire damage
- Bugs
uids:
- Target_HeatMetal_Reapply
properties:
  Cost: Bonus Action
  'Damage: 2~16': 2d8 Fire
  Details:
  - 'CON Save (Spell save DC) (On Save: Target takes full damage, but suffers Disadvantage on attack rolls instead of being disarmed)'
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Heat Metal: Reapply Damage

**Heat Metal: Reapply Damage** is a [level 2 transmutation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to repeat the effects of [Heat Metal](https://bg3.wiki/wiki/Heat_Metal) on the target.

## Description

Make the heated metal pulse with fire and force the creature touching it to drop it or receive [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Ability Checks](https://bg3.wiki/wiki/Ability_Checks).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage: 2~16**: 2d8 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Target takes full damage, but suffers [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on attack rolls instead of being disarmed)
  - Range: 18 m (60 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Casting [Heat Metal](https://bg3.wiki/wiki/Heat_Metal) at a higher level deals an extra 1d8 [Fire](https://bg3.wiki/wiki/Fire) damage for each spell slot level above 2nd when reapplying it.

## Technical details

UID

`Target_HeatMetal_Reapply`

Spell flags

[IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

## Condition: Weapon Dropped!

**[Weapon Dropped!](https://bg3.wiki/wiki/Weapon_Dropped!)**

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- An enemy has made you drop your weapon to the ground.

## Condition: Heat Metal: Disadvantage

**[Heat Metal: Disadvantage](https://bg3.wiki/wiki/Heat_Metal:_Disadvantage)**

Duration: 1 turn

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Ability Checks](https://bg3.wiki/wiki/Ability_Check) until the start of the caster's next Turn.

## How to learn

Other ways to learn:

- Granted the following turn after casting [Heat Metal](https://bg3.wiki/wiki/Heat_Metal) on a target so long as concentration is maintained.

## Bugs

- Due to a khn scripting error, Heat Metal: Reapply can *never* cause an enemy to drop their weapon and will always apply Disadvantage.
