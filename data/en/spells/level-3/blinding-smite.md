---
id: blinding-smite
title_en: Blinding Smite
section: spells/level-3
source_url: https://bg3.wiki/wiki/Blinding_Smite
source_revision: 405735
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Evocation spells
- Constitution saving throws
- Melee weapon attacks
- Actions
- Bonus actions
- Sources of Radiant damage
- Bugs
uids:
- Target_Smite_Blinding
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 3 Spell Slot
  'Damage: 3~24': Normal weapon damage + 3d8 Radiant
  Details:
  - Melee Weapon Attack Roll
  - 'CON Save (On Save: Target takes full damage but isn''t blinded)'
  - 'Range: Normal weapon range'
---

# Blinding Smite

**Blinding Smite** is a [level 3 evocation spell](https://bg3.wiki/wiki/Spells). It allows a [Paladin](https://bg3.wiki/wiki/Paladin) to expend a [Spell Slot](https://bg3.wiki/wiki/Spells#Spell_Slots) to deal additional [Radiant](https://bg3.wiki/wiki/Radiant) damage with a melee weapon attack and possibly blind their target.

## Description

Evoke a heavenly flare and possibly [Blind](https://bg3.wiki/wiki/Blinded_(Blinding_Smite)) your target

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 3~24**: Normal weapon damage+ 3d8 [Radiant](https://bg3.wiki/wiki/Radiant)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Target takes full damage but isn't blinded)
  - Range: Normal weapon range

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Smite_Blinding`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Blinded (Blinding Smite)

**[Blinded](https://bg3.wiki/wiki/Blinded_(Blinding_Smite))**

Duration: 10 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- The affected creature has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll).
- Ranged attacks and spells of the affected creature have a range of 3 m (10 ft).
- Attack Rolls against affected creatures have [Advantage](https://bg3.wiki/wiki/Advantage).
- At the end of each turn, the affected creature makes a [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). If successful, the condition is removed.

## How to learn

Classes:

- Class level 9: [Paladin](https://bg3.wiki/wiki/Paladin)

## Notes

- See [Smite](https://bg3.wiki/wiki/Smite) for additional functionality information.

## Bugs

- All [spell slot](https://bg3.wiki/wiki/Spell_slot) versions of this action change attack animations in Honour mode due to an override in the code.
