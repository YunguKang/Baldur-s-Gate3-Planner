---
id: thunderous-smite
title_en: Thunderous Smite
section: spells/level-1
source_url: https://bg3.wiki/wiki/Thunderous_Smite
source_revision: 405897
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Strength saving throws
- Melee weapon attacks
- Actions
- Bonus actions
- Sources of Thunder damage
- Bugs
uids:
- Target_Smite_Thunderous
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 2~12': Normal weapon damage + 2d6 Thunder
  Details:
  - Melee Weapon Attack Roll
  - 'STR Save (Spell save DC) (On Save: Target takes full damage but isn''t knocked Prone)'
  - 'Range: Normal weapon range'
---

# Thunderous Smite

**Thunderous Smite** is a [level 1 evocation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to cause their melee weapon to ring with [Thunder](https://bg3.wiki/wiki/Thunder) as they strike, pushing targets away and potentially knocking them [Prone](https://bg3.wiki/wiki/Prone).

## Description

Your melee weapon rings with thunder as you strike, pushing your target 3 m (10 ft) away and possibly knocking them [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Thunder](https://bg3.wiki/wiki/Thunder)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Target takes full damage but isn't knocked [Prone](https://bg3.wiki/wiki/Prone))
  - Range: Normal weapon range

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Smite_Thunderous`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 2: [Paladin](https://bg3.wiki/wiki/Paladin)
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Granted by items:

- [Cacophony](https://bg3.wiki/wiki/Cacophony) (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest))

## Notes

- See [Smite](https://bg3.wiki/wiki/Smite) for additional functionality information.
- Targets are only pushed away if they fail the saving throw against Prone.
- Unlike most attacks that move a target by force, this spell does not display a trajectory line showing where the target will be moved.

## Bugs

- The [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) version of this action changes attack animations in Honour mode due to an override in the code.
- Due to a coding error, characters receive two [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) versions of this action in Honour mode, one of which has the DRS changes while the other does not.
- Thunderous Smite upcast to either [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) or [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) does not add fall damage to the knockback effect.
